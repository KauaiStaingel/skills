#!/usr/bin/env python3
"""Validate SVG packaging and the optional JSON flowchart graph."""

from __future__ import annotations

import argparse
import json
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict, deque
from pathlib import Path
from typing import DefaultDict, Dict, List, Optional, Sequence, Set, Tuple


SVG_NS = "http://www.w3.org/2000/svg"


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def parse_number(value: Optional[str]) -> Optional[float]:
    if value is None:
        return None
    cleaned = value.strip().lower()
    for suffix in ("px", "pt", "cm", "mm", "in"):
        if cleaned.endswith(suffix):
            cleaned = cleaned[: -len(suffix)]
            break
    try:
        return float(cleaned)
    except ValueError:
        return None


def validate_svg(path: Path) -> Tuple[List[str], List[str]]:
    errors: List[str] = []
    warnings: List[str] = []
    try:
        root = ET.parse(str(path)).getroot()
    except (OSError, ET.ParseError) as exc:
        return [f"SVG inválido ou ilegível: {exc}"], warnings

    if local_name(root.tag) != "svg":
        errors.append("o elemento raiz não é <svg>")
        return errors, warnings
    if not root.tag.startswith("{" + SVG_NS + "}"):
        errors.append("o namespace SVG oficial está ausente")

    view_box = root.get("viewBox")
    if not view_box:
        errors.append("viewBox ausente; o SVG não escalará de forma previsível")
        vb_width = vb_height = None
    else:
        try:
            parts = [float(part) for part in view_box.replace(",", " ").split()]
            if len(parts) != 4 or parts[2] <= 0 or parts[3] <= 0:
                raise ValueError
            vb_width, vb_height = parts[2], parts[3]
        except ValueError:
            errors.append(f"viewBox inválido: {view_box!r}")
            vb_width = vb_height = None

    width = parse_number(root.get("width"))
    height = parse_number(root.get("height"))
    if width is None or height is None:
        warnings.append("width/height naturais ausentes ou não numéricos")
    elif width < 1200 or height < 700:
        warnings.append(f"canvas natural pequeno para fluxo detalhado: {width:g} × {height:g}")
    if vb_width is not None and vb_height is not None:
        if vb_width < 1200 or vb_height < 700:
            warnings.append(f"viewBox compacto: {vb_width:g} × {vb_height:g}")

    titles = [element for element in root.iter() if local_name(element.tag) == "title"]
    descriptions = [element for element in root.iter() if local_name(element.tag) == "desc"]
    if not titles or not any((element.text or "").strip() for element in titles):
        errors.append("<title> acessível ausente ou vazio")
    if not descriptions or not any((element.text or "").strip() for element in descriptions):
        errors.append("<desc> acessível ausente ou vazio")
    if root.get("role") != "img":
        warnings.append("role=\"img\" ausente no elemento raiz")
    if not root.get("aria-labelledby"):
        errors.append("aria-labelledby ausente no elemento raiz")

    elements = list(root.iter())
    text_elements = [element for element in elements if local_name(element.tag) == "text"]
    if not text_elements:
        errors.append("nenhum texto vetorial encontrado")
    image_elements = [element for element in elements if local_name(element.tag) == "image"]
    if image_elements:
        warnings.append(f"há {len(image_elements)} elemento(s) raster <image>; confirme a qualidade no zoom")
    external_refs = []
    for element in elements:
        for attr, value in element.attrib.items():
            if local_name(attr) == "href" and str(value).startswith(("http://", "https://")):
                external_refs.append(value)
    if external_refs:
        errors.append("o SVG depende de recurso remoto: " + ", ".join(sorted(set(external_refs))))

    node_groups = [element for element in elements if element.get("data-node-id")]
    if not node_groups:
        warnings.append("nenhum data-node-id encontrado; rastreabilidade de nós não pôde ser confirmada")
    edge_paths = [
        element
        for element in elements
        if local_name(element.tag) == "path" and "edge" in element.get("class", "").split()
    ]
    if node_groups and not edge_paths:
        warnings.append("há nós, mas nenhum path com classe edge")
    return errors, warnings


def validate_source(path: Path) -> Tuple[List[str], List[str]]:
    errors: List[str] = []
    warnings: List[str] = []
    try:
        spec = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"fonte JSON inválida ou ilegível: {exc}"], warnings

    if not isinstance(spec, dict):
        return ["a raiz da fonte deve ser um objeto JSON"], warnings
    nodes = spec.get("nodes")
    edges = spec.get("edges")
    if not isinstance(nodes, list) or not nodes:
        return ["nodes deve ser uma lista não vazia"], warnings
    if not isinstance(edges, list):
        return ["edges deve ser uma lista"], warnings

    by_id: Dict[str, dict] = {}
    positions: Dict[Tuple[object, object], str] = {}
    for index, node in enumerate(nodes):
        if not isinstance(node, dict):
            errors.append(f"nodes[{index}] não é um objeto")
            continue
        node_id = str(node.get("id", "")).strip()
        if not node_id:
            errors.append(f"nodes[{index}].id está vazio")
            continue
        if node_id in by_id:
            errors.append(f"id duplicado: {node_id}")
        by_id[node_id] = node
        position = (node.get("row"), node.get("col"))
        if position in positions:
            errors.append(f"posição {position} usada por {positions[position]} e {node_id}")
        positions[position] = node_id
        if not str(node.get("label", "")).strip():
            errors.append(f"nó {node_id} não tem label")

    incoming: DefaultDict[str, List[dict]] = defaultdict(list)
    outgoing: DefaultDict[str, List[dict]] = defaultdict(list)
    for index, edge in enumerate(edges):
        if not isinstance(edge, dict):
            errors.append(f"edges[{index}] não é um objeto")
            continue
        source, target = edge.get("from"), edge.get("to")
        if source not in by_id:
            errors.append(f"edges[{index}].from inexistente: {source!r}")
        if target not in by_id:
            errors.append(f"edges[{index}].to inexistente: {target!r}")
        if source in by_id and target in by_id:
            outgoing[source].append(edge)
            incoming[target].append(edge)
        kind = edge.get("kind", "normal")
        if kind != "normal" and not str(edge.get("label", "")).strip():
            warnings.append(f"conexão {source} → {target} tem kind={kind}, mas não tem label")

    starts = [node_id for node_id, node in by_id.items() if node.get("type") == "start"]
    ends = [node_id for node_id, node in by_id.items() if node.get("type") == "end"]
    if not starts:
        warnings.append("nenhum nó do tipo start")
    if not ends:
        warnings.append("nenhum nó do tipo end")
    for node_id, node in by_id.items():
        node_type = node.get("type")
        if node_type == "decision":
            branches = outgoing[node_id]
            if len(branches) < 2:
                errors.append(f"decisão {node_id} tem menos de duas saídas")
            labels = [str(edge.get("label", "")).strip() for edge in branches]
            if any(not label for label in labels):
                errors.append(f"decisão {node_id} possui saída sem label")
            if len(set(labels)) != len(labels):
                warnings.append(f"decisão {node_id} possui rótulos de saída repetidos")
        if node_type == "end" and outgoing[node_id]:
            errors.append(f"nó final {node_id} possui saída")
        if node_type != "start" and not incoming[node_id]:
            warnings.append(f"nó {node_id} não possui entrada")
        if node_type != "end" and not outgoing[node_id]:
            warnings.append(f"nó {node_id} não possui saída")

    if starts:
        reached: Set[str] = set()
        queue = deque(starts)
        while queue:
            current = queue.popleft()
            if current in reached:
                continue
            reached.add(current)
            queue.extend(edge["to"] for edge in outgoing[current])
        for node_id in sorted(set(by_id) - reached):
            warnings.append(f"nó inalcançável a partir do início: {node_id}")
    return errors, warnings


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Valida um fluxograma SVG e sua fonte JSON opcional.")
    parser.add_argument("svg", type=Path, help="arquivo SVG")
    parser.add_argument("--source", type=Path, help="arquivo .flow.json correspondente")
    parser.add_argument("--strict", action="store_true", help="trata avisos como falha")
    return parser.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    errors, warnings = validate_svg(args.svg)
    if args.source:
        source_errors, source_warnings = validate_source(args.source)
        errors.extend(source_errors)
        warnings.extend(source_warnings)

    for item in errors:
        print(f"ERRO: {item}")
    for item in warnings:
        print(f"AVISO: {item}")
    if errors or (args.strict and warnings):
        print(f"FALHA: {len(errors)} erro(s), {len(warnings)} aviso(s)")
        return 1
    print(f"OK: {args.svg} — {len(warnings)} aviso(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
