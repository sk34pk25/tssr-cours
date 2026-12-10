"""Small build hooks for generated, single-source editorial indexes."""

from __future__ import annotations

import re

from build_glossary import OUTPUT, load_data, render_page, validate
from markdown_security import MarkdownSecurityExtension
from parcours_catalog import model, reorder_courses
from parcours_render import render_parcours, render_msp
from kahoot_catalog import catalog as kahoot_catalog, card as kahoot_card, render_library, MARKER
from source_catalog import load_catalog as load_source_catalog, project_page as project_source_page, label_auxiliary, rewrite_source_links

KAHOOTS = []
SOURCE_CATALOG = {}


def on_config(config):
    """Install security after the configured native Markdown extensions."""
    if not any(isinstance(extension, MarkdownSecurityExtension) for extension in config.markdown_extensions):
        config.markdown_extensions.append(MarkdownSecurityExtension())
    config.nav = reorder_courses(config.nav, model())
    return config


def on_page_markdown(markdown, *, page, config, files):
    """Render libraries without overwriting the editable historical curriculum."""
    if page.file.src_uri == "kahoot/bibliotheque.md":
        return render_library(KAHOOTS)
    markdown = rewrite_source_links(markdown, page.file.src_uri, SOURCE_CATALOG)
    markdown = project_source_page(markdown, page.file.src_uri, SOURCE_CATALOG)
    markdown = label_auxiliary(markdown, page.file.src_uri)
    if page.file.src_uri.startswith(("modules/", "kahoot/")):
        for item in KAHOOTS:
            if not item["legacy"] and page.file.src_uri in {item["moduleId"], item["path"]}:
                markdown = MARKER.sub("", markdown) + '\n\n' + kahoot_card(item, page.file.src_uri)
    if page.file.src_uri == "parcours-tssr/index.md":
        return render_parcours()
    if page.file.src_uri == "msp/index.md":
        return render_msp()
    if page.file.src_uri.startswith("parcours/"):
        return ('!!! info "Étape éditoriale historique"\n'
                '    Le planning complet et ses états actualisés sont disponibles dans '
                '[Parcours TSSR](../parcours-tssr/index.md).\n\n' + markdown)
    return markdown


_IMG_TAG = re.compile(r"<img\b[^>]*>", re.IGNORECASE)


def on_page_content(html, *, page, config, files):  # noqa: ARG001 - MkDocs hook signature
    """Images différées et étiquettes d'accessibilité, sans rien retirer.

    La première image de la page garde un chargement immédiat (affichage
    principal), les suivantes passent en chargement différé natif, sauf
    si un attribut loading est déjà présent.
    """
    seen = 0

    def defer(match: re.Match) -> str:
        nonlocal seen
        seen += 1
        tag = match.group(0)
        if seen == 1 or "loading=" in tag.lower():
            return tag
        extra = ' loading="lazy"'
        if "decoding=" not in tag.lower():
            extra += ' decoding="async"'
        if tag.rstrip().endswith("/>"):
            return tag.rstrip()[:-2].rstrip() + extra + " />"
        return tag[:-1].rstrip() + extra + ">"

    html = _IMG_TAG.sub(defer, html)
    html = _label_table_headers(html)
    return _label_diagrams(html)


_THEAD = re.compile(r"<thead\b[^>]*>.*?</thead>", re.IGNORECASE | re.DOTALL)
_TH_TAG = re.compile(r"<th\b(?![^>]*\bscope=)([^>]*)>", re.IGNORECASE)
_MERMAID_DIV = re.compile(r'<div class="mermaid">', re.IGNORECASE)


def _label_table_headers(html: str) -> str:
    """Portée explicite des en-têtes de colonnes pour les lecteurs d'écran."""

    def add_scope(match: re.Match) -> str:
        return _TH_TAG.sub(r'<th scope="col"\1>', match.group(0))

    return _THEAD.sub(add_scope, html)


def _label_diagrams(html: str) -> str:
    """Les schémas sont annoncés comme tels, pas lus comme du code source.

    Le texte du schéma reste dans la page (repli sans JavaScript) ; seul
    l'arbre d'accessibilité le présente comme une image étiquetée, le
    contenu étant expliqué par le texte du cours autour du schéma.
    """
    return _MERMAID_DIV.sub(
        '<div class="mermaid" role="img" aria-label="Schéma illustrant le texte du cours">',
        html,
    )


def on_pre_build(*, config) -> None:  # noqa: ARG001 - MkDocs hook signature
    """Regenerate the static glossary before MkDocs discovers and indexes pages."""

    global KAHOOTS, SOURCE_CATALOG
    SOURCE_CATALOG = load_source_catalog()
    KAHOOTS = kahoot_catalog()  # Revalidate each build, including live reload.
    course_map, module_map, entries = validate(load_data())
    rendered = render_page(course_map, module_map, entries)
    if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != rendered:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(rendered, encoding="utf-8")
