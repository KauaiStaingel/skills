#!/usr/bin/env python3
"""Render a grid-positioned flowchart JSON file as an accessible vector SVG.

The script uses only Python's standard library so a skill can generate a
zoom-safe artifact without installing Graphviz, Mermaid, or a browser runtime.
"""

from __future__ import annotations

import argparse
import html
import json
import math
import sys
import textwrap
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple


ALLOWED_TYPES = {
    "start",
    "end",
    "process",
    "decision",
    "input",
    "database",
    "subprocess",
    "document",
}

NODE_SIZES = {
    "start": (280, 80),
    "end": (280, 80),
    "process": (300, 104),
    "decision": (300, 176),
    "input": (320, 104),
    "database": (300, 126),
    "subprocess": (300, 104),
    "document": (300, 118),
}

TYPE_LABELS = {
    "start": "Início",
    "end": "Fim",
    "process": "Atividade",
    "decision": "Decisão",
    "input": "Entrada ou saída",
    "database": "Armazenamento",
    "subprocess": "Subprocesso",
    "document": "Documento",
}

EDGE_COLORS = {
    "normal": "#334155",
    "positive": "#087F5B",
    "negative": "#C2415A",
    "return": "#6D4CCB",
    "exception": "#A15C00",
}


@dataclass(frozen=True)
class NodeBox:
    node_id: str
    node_type: str
    label: str
    x: float
    y: float
    width: float
    height: float

    @property
    def cx(self) -> float:
        return self.x + self.width / 2

    @property
    def cy(self) -> float:
        return self.y + self.height / 2

    @property
    def left(self) -> float:
        return self.x

    @property
    def right(self) -> float:
        return self.x + self.width

    @property
    def top(self) -> float:
        return self.y

    @property
    def bottom(self) -> float:
        return self.y + self.height


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def number(value: float) -> str:
    return str(int(round(value)))


def load_spec(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"não foi possível ler {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError("a raiz da especificação deve ser um objeto JSON")
    return data


def validate_spec(spec: dict) -> None:
    errors: List[str] = []
    if not str(spec.get("title", "")).strip():
        errors.append("title é obrigatório")
    if not str(spec.get("description", "")).strip():
        errors.append("description é obrigatório para acessibilidade")
    nodes = spec.get("nodes")
    edges = spec.get("edges")
    if not isinstance(nodes, list) or not nodes:
        errors.append("nodes deve ser uma lista não vazia")
        nodes = []
    if not isinstance(edges, list):
        errors.append("edges deve ser uma lista")
        edges = []

    ids = set()
    positions = set()
    for index, node in enumerate(nodes):
        prefix = f"nodes[{index}]"
        if not isinstance(node, dict):
            errors.append(f"{prefix} deve ser um objeto")
            continue
        node_id = str(node.get("id", "")).strip()
        if not node_id:
            errors.append(f"{prefix}.id é obrigatório")
        elif node_id in ids:
            errors.append(f"id duplicado: {node_id}")
        ids.add(node_id)
        node_type = node.get("type")
        if node_type not in ALLOWED_TYPES:
            errors.append(f"{prefix}.type inválido: {node_type!r}")
        if not str(node.get("label", "")).strip():
            errors.append(f"{prefix}.label é obrigatório")
        row, col = node.get("row"), node.get("col")
        if not isinstance(row, int) or row < 0:
            errors.append(f"{prefix}.row deve ser inteiro >= 0")
        if not isinstance(col, int) or col < 0:
            errors.append(f"{prefix}.col deve ser inteiro >= 0")
        if isinstance(row, int) and isinstance(col, int):
            if (row, col) in positions:
                errors.append(f"posição duplicada em row={row}, col={col}")
            positions.add((row, col))

    for index, edge in enumerate(edges):
        prefix = f"edges[{index}]"
        if not isinstance(edge, dict):
            errors.append(f"{prefix} deve ser um objeto")
            continue
        source, target = edge.get("from"), edge.get("to")
        if source not in ids:
            errors.append(f"{prefix}.from referencia nó inexistente: {source!r}")
        if target not in ids:
            errors.append(f"{prefix}.to referencia nó inexistente: {target!r}")
        kind = edge.get("kind", "normal")
        if kind not in EDGE_COLORS:
            errors.append(f"{prefix}.kind inválido: {kind!r}")

    if errors:
        raise ValueError("especificação inválida:\n- " + "\n- ".join(errors))


def wrap_label(label: str, node_type: str) -> List[str]:
    width = 26 if node_type == "decision" else 30
    lines: List[str] = []
    for paragraph in str(label).splitlines() or [""]:
        wrapped = textwrap.wrap(
            paragraph,
            width=width,
            break_long_words=False,
            break_on_hyphens=False,
        )
        lines.extend(wrapped or [""])
    return lines[:4]


def build_boxes(spec: dict) -> Tuple[Dict[str, NodeBox], int, int]:
    nodes: Sequence[dict] = spec["nodes"]
    max_row = max(node["row"] for node in nodes)
    max_col = max(node["col"] for node in nodes)
    min_width = int(spec.get("min_width", 1800))
    min_height = int(spec.get("min_height", 1200))
    grid_x = int(spec.get("grid_x", 420))
    grid_y = int(spec.get("grid_y", 240))
    margin_x = int(spec.get("margin_x", 190))
    top_offset = int(spec.get("top_offset", 230))
    footer = 150

    content_width = margin_x * 2 + max_col * grid_x + 320
    content_height = top_offset + max_row * grid_y + 190 + footer
    canvas_width = max(min_width, content_width)
    canvas_height = max(min_height, content_height)
    extra_x = (canvas_width - content_width) / 2

    boxes: Dict[str, NodeBox] = {}
    for node in nodes:
        width, height = NODE_SIZES[node["type"]]
        cx = extra_x + margin_x + node["col"] * grid_x + 160
        cy = top_offset + node["row"] * grid_y + 90
        boxes[node["id"]] = NodeBox(
            node_id=node["id"],
            node_type=node["type"],
            label=str(node["label"]),
            x=cx - width / 2,
            y=cy - height / 2,
            width=width,
            height=height,
        )
    return boxes, canvas_width, canvas_height


def node_shape(box: NodeBox) -> str:
    x, y, w, h = box.x, box.y, box.width, box.height
    node_type = box.node_type
    common = f'class="node-shape node-{esc(node_type)}"'
    if node_type in {"start", "end"}:
        return (
            f'<rect {common} x="{number(x)}" y="{number(y)}" '
            f'width="{number(w)}" height="{number(h)}" rx="{number(h / 2)}"/>'
        )
    if node_type == "decision":
        points = [
            (box.cx, y),
            (x + w, box.cy),
            (box.cx, y + h),
            (x, box.cy),
        ]
        return f'<polygon {common} points="' + " ".join(
            f"{number(px)},{number(py)}" for px, py in points
        ) + '"/>'
    if node_type == "input":
        skew = 34
        points = [(x + skew, y), (x + w, y), (x + w - skew, y + h), (x, y + h)]
        return f'<polygon {common} points="' + " ".join(
            f"{number(px)},{number(py)}" for px, py in points
        ) + '"/>'
    if node_type == "database":
        ry = 15
        body_y = y + ry
        body_h = h - 2 * ry
        return "".join(
            [
                f'<rect {common} x="{number(x)}" y="{number(body_y)}" width="{number(w)}" height="{number(body_h)}"/>',
                f'<ellipse {common} cx="{number(box.cx)}" cy="{number(body_y)}" rx="{number(w / 2)}" ry="{ry}"/>',
                f'<path {common} d="M {number(x)} {number(y + h - ry)} A {number(w / 2)} {ry} 0 0 0 {number(x + w)} {number(y + h - ry)}"/>',
            ]
        )
    if node_type == "document":
        wave = 16
        d = (
            f"M {number(x)} {number(y)} H {number(x + w)} V {number(y + h - wave)} "
            f"C {number(x + w * 0.75)} {number(y + h + wave)} "
            f"{number(x + w * 0.25)} {number(y + h - wave * 2)} "
            f"{number(x)} {number(y + h)} Z"
        )
        return f'<path {common} d="{d}"/>'
    rect = (
        f'<rect {common} x="{number(x)}" y="{number(y)}" '
        f'width="{number(w)}" height="{number(h)}" rx="14"/>'
    )
    if node_type == "subprocess":
        return rect + (
            f'<path class="subprocess-bars" d="M {number(x + 24)} {number(y)} V {number(y + h)} '
            f'M {number(x + w - 24)} {number(y)} V {number(y + h)}"/>'
        )
    return rect


def node_text(box: NodeBox) -> str:
    lines = wrap_label(box.label, box.node_type)
    line_height = 25
    start_y = box.cy - ((len(lines) - 1) * line_height) / 2
    tspans = []
    for index, line in enumerate(lines):
        weight = "650" if box.node_type in {"start", "end", "decision"} else "560"
        tspans.append(
            f'<tspan x="{number(box.cx)}" y="{number(start_y + index * line_height)}" '
            f'font-weight="{weight}">{esc(line)}</tspan>'
        )
    return f'<text class="node-label" text-anchor="middle">{"".join(tspans)}</text>'


def edge_route(source: NodeBox, target: NodeBox, edge_index: int) -> Tuple[str, float, float]:
    dx, dy = target.cx - source.cx, target.cy - source.cy
    gap = 10
    if dy > 40:
        sx, sy = source.cx, source.bottom + gap
        tx, ty = target.cx, target.top - gap
        mid_y = sy + (ty - sy) / 2
        path = f"M {number(sx)} {number(sy)} V {number(mid_y)} H {number(tx)} V {number(ty)}"
        return path, sx + (tx - sx) * 0.48, mid_y - 12
    if dy < -40:
        if source.cx <= target.cx:
            sx, sy = source.left - gap, source.cy
            tx, ty = target.left - gap, target.cy
            outer_x = min(source.left, target.left) - 90 - (edge_index % 4) * 28
        else:
            sx, sy = source.right + gap, source.cy
            tx, ty = target.right + gap, target.cy
            outer_x = max(source.right, target.right) + 90 + (edge_index % 4) * 28
        path = f"M {number(sx)} {number(sy)} H {number(outer_x)} V {number(ty)} H {number(tx)}"
        return path, outer_x, sy + (ty - sy) * 0.5 - 14
    if dx >= 0:
        sx, sy = source.right + gap, source.cy
        tx, ty = target.left - gap, target.cy
    else:
        sx, sy = source.left - gap, source.cy
        tx, ty = target.right + gap, target.cy
    mid_x = sx + (tx - sx) / 2
    path = f"M {number(sx)} {number(sy)} H {number(mid_x)} V {number(ty)} H {number(tx)}"
    return path, mid_x, min(sy, ty) - 14


def edge_label(label: str, x: float, y: float, kind: str) -> str:
    if not label:
        return ""
    width = max(54, min(260, len(label) * 10 + 24))
    return (
        f'<g class="edge-label-group" transform="translate({number(x)}, {number(y)})">'
        f'<rect x="{number(-width / 2)}" y="-20" width="{number(width)}" height="34" rx="10"/>'
        f'<text class="edge-label edge-label-{esc(kind)}" text-anchor="middle" y="3">{esc(label)}</text>'
        "</g>"
    )


def render(spec: dict) -> str:
    validate_spec(spec)
    boxes, canvas_width, canvas_height = build_boxes(spec)
    title = str(spec["title"]).strip()
    description = str(spec["description"]).strip()
    meta = str(spec.get("meta", "")).strip()

    edge_parts: List[str] = []
    label_parts: List[str] = []
    for index, edge in enumerate(spec["edges"]):
        source = boxes[edge["from"]]
        target = boxes[edge["to"]]
        kind = str(edge.get("kind", "normal"))
        label = str(edge.get("label", "")).strip()
        path, label_x, label_y = edge_route(source, target, index)
        edge_parts.append(
            f'<path class="edge edge-{esc(kind)}" d="{path}" '
            f'marker-end="url(#arrow-{esc(kind)})"/>'
        )
        label_parts.append(edge_label(label, label_x, label_y, kind))

    node_parts: List[str] = []
    for node in spec["nodes"]:
        box = boxes[node["id"]]
        node_parts.append(
            f'<g class="node" data-node-id="{esc(box.node_id)}" '
            f'aria-label="{esc(TYPE_LABELS[box.node_type])}: {esc(box.label)}">'
            f"{node_shape(box)}{node_text(box)}</g>"
        )

    marker_defs = []
    for kind, color in EDGE_COLORS.items():
        marker_defs.append(
            f'<marker id="arrow-{kind}" markerWidth="12" markerHeight="12" refX="10" refY="6" '
            f'orient="auto" markerUnits="strokeWidth"><path d="M 0 0 L 12 6 L 0 12 z" fill="{color}"/></marker>'
        )

    meta_line = (
        f'<text class="meta" x="{number(canvas_width - 96)}" y="{number(canvas_height - 54)}" '
        f'text-anchor="end">{esc(meta)}</text>'
        if meta
        else ""
    )

    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{canvas_width}" height="{canvas_height}"
     viewBox="0 0 {canvas_width} {canvas_height}" role="img"
     aria-labelledby="flowchart-title flowchart-desc" preserveAspectRatio="xMidYMid meet">
  <title id="flowchart-title">{esc(title)}</title>
  <desc id="flowchart-desc">{esc(description)}</desc>
  <defs>
    {''.join(marker_defs)}
    <style><![CDATA[
      :root {{ color-scheme: light; }}
      .canvas {{ fill: #F8FAFC; }}
      .title {{ fill: #102A43; font: 700 42px Inter, ui-sans-serif, system-ui, -apple-system, sans-serif; }}
      .subtitle {{ fill: #52606D; font: 400 20px Inter, ui-sans-serif, system-ui, -apple-system, sans-serif; }}
      .rule {{ stroke: #CBD5E1; stroke-width: 2; }}
      .node-shape {{ stroke: #243B53; stroke-width: 3; fill: #FFFFFF; vector-effect: non-scaling-stroke; }}
      .node-start {{ fill: #E8F3FF; stroke: #1769AA; }}
      .node-end {{ fill: #EAF7F1; stroke: #087F5B; stroke-width: 4; }}
      .node-decision {{ fill: #FFF6DD; stroke: #9A6700; }}
      .node-input {{ fill: #F2EEFF; stroke: #6D4CCB; }}
      .node-database {{ fill: #EAF4F8; stroke: #247A8B; }}
      .node-subprocess {{ fill: #F1F5F9; stroke: #334E68; }}
      .node-document {{ fill: #FFF0F3; stroke: #B33A5B; }}
      .subprocess-bars {{ stroke: #334E68; stroke-width: 3; fill: none; vector-effect: non-scaling-stroke; }}
      .node-label {{ fill: #102A43; font: 560 20px Inter, ui-sans-serif, system-ui, -apple-system, sans-serif; }}
      .edge {{ fill: none; stroke: #334155; stroke-width: 4; stroke-linejoin: round; stroke-linecap: round; vector-effect: non-scaling-stroke; }}
      .edge-positive {{ stroke: #087F5B; }}
      .edge-negative {{ stroke: #C2415A; stroke-dasharray: 11 7; }}
      .edge-return {{ stroke: #6D4CCB; stroke-dasharray: 6 6; }}
      .edge-exception {{ stroke: #A15C00; stroke-dasharray: 14 6 3 6; }}
      .edge-label-group rect {{ fill: #FFFFFF; stroke: #CBD5E1; stroke-width: 1.5; }}
      .edge-label {{ fill: #334155; font: 650 17px Inter, ui-sans-serif, system-ui, -apple-system, sans-serif; }}
      .edge-label-positive {{ fill: #087F5B; }}
      .edge-label-negative {{ fill: #9F2945; }}
      .edge-label-return {{ fill: #5B3FB4; }}
      .edge-label-exception {{ fill: #8A4E00; }}
      .meta {{ fill: #64748B; font: 400 15px Inter, ui-sans-serif, system-ui, -apple-system, sans-serif; }}
    ]]></style>
  </defs>
  <rect class="canvas" width="{canvas_width}" height="{canvas_height}"/>
  <text class="title" x="96" y="82">{esc(title)}</text>
  <text class="subtitle" x="96" y="122">{esc(description)}</text>
  <path class="rule" d="M 96 154 H {canvas_width - 96}"/>
  <g class="edges">{''.join(edge_parts)}</g>
  <g class="edge-labels">{''.join(label_parts)}</g>
  <g class="nodes">{''.join(node_parts)}</g>
  {meta_line}
</svg>
'''


def parse_args(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Renderiza uma especificação JSON de fluxograma em SVG vetorial."
    )
    parser.add_argument("source", type=Path, help="arquivo .flow.json")
    parser.add_argument("output", type=Path, help="arquivo .svg de saída")
    return parser.parse_args(argv)


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    try:
        spec = load_spec(args.source)
        svg = render(spec)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(svg, encoding="utf-8")
    except ValueError as exc:
        print(f"ERRO: {exc}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"ERRO: não foi possível gravar {args.output}: {exc}", file=sys.stderr)
        return 2
    print(f"OK: {args.output} ({len(spec['nodes'])} nós, {len(spec['edges'])} conexões)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
