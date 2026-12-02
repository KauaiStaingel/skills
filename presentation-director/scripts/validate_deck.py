#!/usr/bin/env python3
"""Validate structural invariants of a Presentation Director HTML deck."""

from __future__ import annotations

import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse


WORD_LIMITS = {
    "live": 70,
    "executive": 115,
    "pitch": 80,
    "read": 220,
    "report": 220,
}


def class_names(attrs: dict[str, str | None]) -> set[str]:
    return set((attrs.get("class") or "").split())


def is_remote(value: str | None) -> bool:
    if not value:
        return False
    return urlparse(value).scheme in {"http", "https"}


class DeckParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.has_doctype = False
        self.lang = ""
        self.has_viewport = False
        self.slides: list[dict[str, object]] = []
        self.current_slide: dict[str, object] | None = None
        self.slide_section_depth = 0
        self.current_heading: list[str] | None = None
        self.buttons = 0
        self.role_buttons = 0
        self.missing_alt = 0
        self.ids: list[str] = []
        self.remote_assets: list[str] = []

    def handle_decl(self, decl: str) -> None:
        if decl.strip().lower() == "doctype html":
            self.has_doctype = True

    def handle_starttag(self, tag: str, attrs_list: list[tuple[str, str | None]]) -> None:
        attrs = dict(attrs_list)
        tag = tag.lower()

        if tag == "html":
            self.lang = (attrs.get("lang") or "").strip()
        elif tag == "meta" and (attrs.get("name") or "").lower() == "viewport":
            self.has_viewport = True

        element_id = attrs.get("id")
        if element_id:
            self.ids.append(element_id)

        if tag == "button":
            self.buttons += 1
        if (attrs.get("role") or "").lower() == "button":
            self.role_buttons += 1

        if tag == "img":
            if "alt" not in attrs:
                self.missing_alt += 1
            if is_remote(attrs.get("src")):
                self.remote_assets.append(attrs.get("src") or "")
        elif tag == "script" and is_remote(attrs.get("src")):
            self.remote_assets.append(attrs.get("src") or "")
        elif tag == "link" and "stylesheet" in (attrs.get("rel") or "").lower() and is_remote(attrs.get("href")):
            self.remote_assets.append(attrs.get("href") or "")
        elif tag in {"video", "audio", "source"} and is_remote(attrs.get("src")):
            self.remote_assets.append(attrs.get("src") or "")

        classes = class_names(attrs)
        if tag == "section" and "slide" in classes:
            self.current_slide = {
                "classes": classes,
                "aria_hidden": attrs.get("aria-hidden"),
                "headings": [],
                "text": [],
            }
            self.slides.append(self.current_slide)
            self.slide_section_depth = 1
        elif self.current_slide is not None and tag == "section":
            self.slide_section_depth += 1

        if self.current_slide is not None and tag in {"h1", "h2"}:
            self.current_heading = []

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if self.current_slide is not None and tag in {"h1", "h2"} and self.current_heading is not None:
            heading = " ".join(" ".join(self.current_heading).split())
            headings = self.current_slide["headings"]
            assert isinstance(headings, list)
            headings.append(heading)
            self.current_heading = None

        if self.current_slide is not None and tag == "section":
            self.slide_section_depth -= 1
            if self.slide_section_depth == 0:
                self.current_slide = None

    def handle_data(self, data: str) -> None:
        if self.current_slide is None:
            return
        value = " ".join(data.split())
        if not value:
            return
        text = self.current_slide["text"]
        assert isinstance(text, list)
        text.append(value)
        if self.current_heading is not None:
            self.current_heading.append(value)


def words(value: str) -> list[str]:
    return re.findall(r"[\wÀ-ÿ]+(?:[-’'][\wÀ-ÿ]+)?", value, flags=re.UNICODE)


def validate(path: Path, mode: str) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    try:
        raw = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        return [f"E000 Não foi possível ler {path}: {exc}"], []

    parser = DeckParser()
    try:
        parser.feed(raw)
        parser.close()
    except Exception as exc:  # HTMLParser may surface malformed declarations.
        errors.append(f"E001 Falha ao interpretar o HTML: {exc}")
        return errors, warnings

    if not parser.has_doctype:
        errors.append("E002 Falta <!doctype html>.")
    if not parser.lang:
        errors.append("E003 O elemento <html> precisa do atributo lang.")
    if not parser.has_viewport:
        errors.append("E004 Falta meta viewport.")
    if not parser.slides:
        errors.append('E005 Nenhum <section class="slide"> foi encontrado.')
        return errors, warnings
    if len(parser.slides) < 2:
        warnings.append("W001 O deck possui menos de dois slides.")

    active_count = sum("is-active" in slide["classes"] for slide in parser.slides)
    visible_count = sum(slide["aria_hidden"] == "false" for slide in parser.slides)
    if active_count != 1:
        errors.append(f"E006 Deve existir exatamente um slide com is-active; encontrados {active_count}.")
    if visible_count != 1:
        errors.append(f"E007 Deve existir exatamente um slide inicial com aria-hidden=\"false\"; encontrados {visible_count}.")

    headings_seen: dict[str, int] = {}
    word_limit = WORD_LIMITS[mode]
    for index, slide in enumerate(parser.slides, start=1):
        headings = slide["headings"]
        text_parts = slide["text"]
        assert isinstance(headings, list)
        assert isinstance(text_parts, list)
        if not headings or not any(headings):
            errors.append(f"E008 Slide {index} não possui h1 ou h2 com texto.")
        else:
            heading = str(headings[0]).strip()
            key = heading.casefold()
            headings_seen[key] = headings_seen.get(key, 0) + 1
            heading_limit = 20 if mode in {"live", "pitch"} else 30
            if len(words(heading)) > heading_limit:
                warnings.append(
                    f"W002 Slide {index}: título com {len(words(heading))} palavras; revise concisão e hierarquia."
                )

        text = " ".join(str(part) for part in text_parts)
        count = len(words(text))
        if count == 0:
            errors.append(f"E009 Slide {index} está vazio.")
        elif count > word_limit:
            warnings.append(
                f"W003 Slide {index}: {count} palavras excedem a referência de {word_limit} para o modo {mode}."
            )

    duplicates = [heading for heading, count in headings_seen.items() if count > 1]
    if duplicates:
        errors.append(f"E010 Títulos de slide duplicados: {', '.join(duplicates)}.")

    duplicate_ids = sorted({value for value in parser.ids if parser.ids.count(value) > 1})
    if duplicate_ids:
        errors.append(f"E011 IDs duplicados: {', '.join(duplicate_ids)}.")
    if parser.missing_alt:
        errors.append(f"E012 {parser.missing_alt} imagem(ns) sem atributo alt.")
    if parser.buttons or parser.role_buttons:
        errors.append(
            f"E013 Navegação deve usar somente setas; encontrados {parser.buttons} <button> e {parser.role_buttons} role=button."
        )

    for key in ("ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"):
        if key not in raw:
            errors.append(f"E014 A navegação não referencia {key}.")
    if not re.search(r"addEventListener\s*\(\s*['\"]keydown['\"]", raw):
        errors.append("E015 Não foi encontrado listener de keydown.")
    if "preventDefault" not in raw:
        errors.append("E016 A navegação por setas deve impedir o comportamento padrão.")

    alternative_handlers = []
    for event_name in ("click", "wheel", "touchstart", "touchend"):
        if re.search(rf"addEventListener\s*\(\s*['\"]{event_name}['\"]", raw):
            alternative_handlers.append(event_name)
    if alternative_handlers:
        errors.append(
            "E017 Foram encontrados métodos alternativos de navegação ou interação: "
            + ", ".join(alternative_handlers)
            + "."
        )

    if "--deck-width" not in raw or "--deck-height" not in raw:
        errors.append("E018 Defina --deck-width e --deck-height para o palco 16:9.")
    if not re.search(r"--deck-width\s*:\s*1600\b", raw) or not re.search(r"--deck-height\s*:\s*900\b", raw):
        warnings.append("W004 O palco não declara explicitamente 1600 × 900.")
    if "prefers-reduced-motion" not in raw:
        warnings.append("W005 Falta tratamento para prefers-reduced-motion.")
    if "@media print" not in raw:
        warnings.append("W006 Falta estilo de impressão/PDF.")
    if "overflow: hidden" not in raw and "overflow:hidden" not in raw:
        warnings.append("W007 Não foi encontrado overflow hidden; confirme ausência de rolagem.")

    if parser.remote_assets:
        unique_assets = sorted(set(parser.remote_assets))
        preview = ", ".join(unique_assets[:3])
        suffix = "..." if len(unique_assets) > 3 else ""
        warnings.append(f"W008 Assets remotos podem quebrar o modo offline: {preview}{suffix}")

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path, help="Caminho para o index.html do deck")
    parser.add_argument("--mode", choices=sorted(WORD_LIMITS), default="live")
    parser.add_argument("--strict", action="store_true", help="Trata avisos como falha")
    args = parser.parse_args()

    if args.html.suffix.lower() not in {".html", ".htm"}:
        print("[ERROR] E019 O arquivo precisa ter extensão .html ou .htm.")
        return 1

    errors, warnings = validate(args.html, args.mode)
    for message in errors:
        print(f"[ERROR] {message}")
    for message in warnings:
        print(f"[WARN]  {message}")

    print(
        f"Validação concluída: {len(errors)} erro(s), {len(warnings)} aviso(s), "
        f"modo={args.mode}."
    )
    return 1 if errors or (args.strict and warnings) else 0


if __name__ == "__main__":
    sys.exit(main())
