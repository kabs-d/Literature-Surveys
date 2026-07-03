#!/usr/bin/env python3
"""Export a public Notion literature-survey database to Markdown.

This script is intentionally read-only with respect to Notion. It regenerates
the local survey README, per-paper Markdown files, CSV/JSON indexes, and local
copies of Notion image attachments.
"""

from __future__ import annotations

import csv
import json
import mimetypes
import re
import shutil
import sys
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any


NOTION_API = "https://app.notion.com/api/v3"
NOTION_IMAGE_PROXY = "https://www.notion.so/image"
DEFAULT_CONFIG = (
    Path(__file__).resolve().parents[1]
    / "surveys"
    / "multimodal-llm-literature-survey"
    / "survey.config.json"
)


class SyncWarning(Exception):
    """Raised for recoverable export problems."""


@dataclass
class PageExport:
    row_id: str
    title: str
    slug: str
    metadata: dict[str, str]
    tags: list[str]
    link: str
    notion_url: str
    notes_file: str


def post_json(path: str, payload: dict[str, Any]) -> dict[str, Any]:
    data = json.dumps(payload, separators=(",", ":")).encode("utf-8")
    request = urllib.request.Request(
        f"{NOTION_API}/{path}",
        data=data,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "Literature-Surveys-Exporter/1.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=45) as response:
        return json.loads(response.read().decode("utf-8"))


def load_page(page_id: str, limit: int = 500) -> dict[str, Any]:
    return post_json(
        "loadPageChunk",
        {
            "pageId": page_id,
            "limit": limit,
            "cursor": {"stack": []},
            "chunkNumber": 0,
            "verticalColumns": False,
        },
    )


def get_record(record_map: dict[str, Any], table: str, record_id: str) -> dict[str, Any] | None:
    wrapper = record_map.get(table, {}).get(record_id)
    if not wrapper:
        return None
    return wrapper.get("value", {}).get("value")


def rich_text_plain(value: Any) -> str:
    if not value:
        return ""
    parts: list[str] = []
    for segment in value:
        if isinstance(segment, list) and segment:
            parts.append(str(segment[0]))
        elif isinstance(segment, str):
            parts.append(segment)
    return "".join(parts).strip()


def rich_text_markdown(value: Any) -> str:
    if not value:
        return ""
    parts: list[str] = []
    for segment in value:
        if isinstance(segment, str):
            parts.append(segment)
            continue
        if not isinstance(segment, list) or not segment:
            continue

        text = str(segment[0])
        decorations = segment[1] if len(segment) > 1 and isinstance(segment[1], list) else []
        link = None
        bold = italic = code = strike = False

        for decoration in decorations:
            if not isinstance(decoration, list) or not decoration:
                continue
            kind = decoration[0]
            if kind == "a" and len(decoration) > 1:
                link = str(decoration[1])
            elif kind == "b":
                bold = True
            elif kind == "i":
                italic = True
            elif kind == "c":
                code = True
            elif kind == "s":
                strike = True

        rendered = text.replace("|", "\\|")
        if code:
            rendered = f"`{rendered}`"
        if bold:
            rendered = f"**{rendered}**"
        if italic:
            rendered = f"*{rendered}*"
        if strike:
            rendered = f"~~{rendered}~~"
        if link:
            rendered = f"[{rendered}]({link})"
        parts.append(rendered)

    return "".join(parts).strip()


def property_value(page: dict[str, Any], property_id: str) -> str:
    return rich_text_plain(page.get("properties", {}).get(property_id))


def slugify(value: str, fallback: str) -> str:
    slug = value.lower()
    slug = re.sub(r"[^a-z0-9]+", "-", slug)
    slug = re.sub(r"-+", "-", slug).strip("-")
    return slug or fallback


def markdown_escape_table(value: str) -> str:
    return value.replace("\\", "\\\\").replace("|", "\\|").replace("\n", "<br>")


def note_url(row_id: str) -> str:
    return f"https://app.notion.com/p/{row_id.replace('-', '')}"


def split_tags(value: str) -> list[str]:
    return [part.strip() for part in value.split(",") if part.strip()]


def image_proxy_url(source: str, block: dict[str, Any]) -> str:
    if source.startswith("http://") or source.startswith("https://"):
        return source

    encoded_source = urllib.parse.quote(source, safe="")
    block_id = block["id"]
    space_id = block.get("space_id", "")
    return (
        f"{NOTION_IMAGE_PROXY}/{encoded_source}"
        f"?table=block&id={block_id}&spaceId={space_id}&width=2000&userId=&cache=v2"
    )


def extension_from_content_type(content_type: str | None) -> str:
    if not content_type:
        return ".bin"
    content_type = content_type.split(";")[0].strip().lower()
    return mimetypes.guess_extension(content_type) or ".bin"


def safe_filename(value: str, fallback: str) -> str:
    name = Path(value).name if value else fallback
    stem = Path(name).stem or fallback
    suffix = Path(name).suffix
    stem = re.sub(r"[^A-Za-z0-9._-]+", "-", stem).strip("-._") or fallback
    suffix = re.sub(r"[^A-Za-z0-9.]+", "", suffix)
    return f"{stem}{suffix}"


def download_asset(url: str, destination: Path) -> str | None:
    request = urllib.request.Request(url, headers={"User-Agent": "Literature-Surveys-Exporter/1.0"})
    with urllib.request.urlopen(request, timeout=60) as response:
        data = response.read()
        content_type = response.headers.get("Content-Type")

    if destination.suffix == ".bin":
        destination = destination.with_suffix(extension_from_content_type(content_type))

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(data)
    return destination.name


def render_child_blocks(
    record_map: dict[str, Any],
    child_ids: list[str],
    paper_slug: str,
    assets_dir: Path,
    warnings: list[str],
    depth: int = 0,
) -> list[str]:
    lines: list[str] = []
    image_count = 0

    for child_id in child_ids:
        block = get_record(record_map, "block", child_id)
        if not block:
            continue

        block_type = block.get("type", "")
        properties = block.get("properties", {})
        text = rich_text_markdown(properties.get("title"))

        if block_type in {"header", "sub_header", "sub_sub_header"}:
            level = {"header": 2, "sub_header": 2, "sub_sub_header": 3}[block_type]
            if text:
                lines.extend(["", f"{'#' * level} {text}", ""])
        elif block_type == "text":
            if text:
                lines.extend([text, ""])
        elif block_type == "bulleted_list":
            if text:
                lines.append(f"- {text}")
        elif block_type == "numbered_list":
            if text:
                lines.append(f"1. {text}")
        elif block_type == "quote":
            if text:
                lines.extend([f"> {line}" for line in text.splitlines()])
                lines.append("")
        elif block_type == "code":
            language = block.get("format", {}).get("code_language") or ""
            lines.extend(["", f"```{language}", text, "```", ""])
        elif block_type == "image":
            image_count += 1
            source = (
                block.get("format", {}).get("display_source")
                or rich_text_plain(properties.get("source"))
            )
            title = rich_text_plain(properties.get("title")) or f"image-{image_count}.bin"
            filename = safe_filename(title, f"image-{image_count}.bin")
            filename = f"{image_count:02d}-{filename}"
            destination = assets_dir / paper_slug / filename
            if source:
                try:
                    saved_name = download_asset(image_proxy_url(source, block), destination)
                    relative = f"../assets/{paper_slug}/{saved_name}"
                    alt = title.replace("[", "(").replace("]", ")")
                    lines.extend(["", f"![{alt}]({relative})", ""])
                except (OSError, urllib.error.URLError, urllib.error.HTTPError) as exc:
                    warnings.append(f"Could not download image for {paper_slug}: {exc}")
                    lines.extend(["", f"[Image: {title}]({source})", ""])
            else:
                warnings.append(f"Image block {block.get('id')} in {paper_slug} had no source")
        elif text:
            lines.extend([text, ""])

        nested_ids = block.get("content") or []
        if nested_ids:
            lines.extend(render_child_blocks(record_map, nested_ids, paper_slug, assets_dir, warnings, depth + 1))

    return lines


def write_paper_markdown(
    survey_dir: Path,
    page: dict[str, Any],
    export: PageExport,
    body_lines: list[str],
) -> None:
    paper_path = survey_dir / export.notes_file
    paper_path.parent.mkdir(parents=True, exist_ok=True)

    metadata_rows = [
        ("Year", export.metadata.get("year", "")),
        ("Venue", export.metadata.get("venue", "")),
        ("Status", export.metadata.get("status", "")),
        ("Topic Tags", ", ".join(export.tags)),
        ("Priority", export.metadata.get("priority", "")),
        ("Authors", export.metadata.get("authors", "")),
        ("Paper Link", export.link),
        ("Notion Page", export.notion_url),
    ]

    lines = [
        f"# {export.title}",
        "",
        "<!-- Generated from Notion by tools/sync_notion_survey.py. Edit Notion, then rerun sync. -->",
        "",
        "## Metadata",
        "",
        "| Field | Value |",
        "| --- | --- |",
    ]

    for key, value in metadata_rows:
        if value:
            if key.endswith("Link") or key == "Notion Page":
                value = f"[{value}]({value})"
            lines.append(f"| {key} | {markdown_escape_table(value)} |")

    lines.extend(["", "## Notes", ""])
    meaningful = [line for line in body_lines if line.strip()]
    if meaningful:
        lines.extend(body_lines)
    else:
        lines.append("_No readable body notes were found._")

    paper_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def write_survey_readme(survey_dir: Path, title: str, exports: list[PageExport], skipped: list[str]) -> None:
    lines = [
        f"# {title}",
        "",
        "<!-- Generated from Notion by ../../tools/sync_notion_survey.py. Edit Notion, then rerun sync. -->",
        "",
        "This folder mirrors the source Notion database into GitHub-readable Markdown.",
        "",
        "## Papers",
        "",
        "| Title | Year | Venue | Status | Topic Tags | Priority | Paper | Notes |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]

    for item in exports:
        paper = f"[Paper]({item.link})" if item.link else ""
        notes = f"[Notes]({item.notes_file.replace(' ', '%20')})"
        tags = ", ".join(item.tags)
        lines.append(
            "| "
            + " | ".join(
                [
                    markdown_escape_table(item.title),
                    markdown_escape_table(item.metadata.get("year", "")),
                    markdown_escape_table(item.metadata.get("venue", "")),
                    markdown_escape_table(item.metadata.get("status", "")),
                    markdown_escape_table(tags),
                    markdown_escape_table(item.metadata.get("priority", "")),
                    paper,
                    notes,
                ]
            )
            + " |"
        )

    if skipped:
        lines.extend(["", "## Skipped Rows", ""])
        for row_id in skipped:
            lines.append(f"- `{row_id}` did not return a readable Notion page block.")

    (survey_dir / "README.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def write_indexes(survey_dir: Path, exports: list[PageExport]) -> None:
    rows = []
    for item in exports:
        rows.append(
            {
                "id": item.row_id,
                "title": item.title,
                "authors": item.metadata.get("authors", ""),
                "year": item.metadata.get("year", ""),
                "venue": item.metadata.get("venue", ""),
                "status": item.metadata.get("status", ""),
                "topic_tags": item.tags,
                "priority": item.metadata.get("priority", ""),
                "link": item.link,
                "notes_file": item.notes_file,
                "notion_url": item.notion_url,
            }
        )

    with (survey_dir / "papers.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "id",
                "title",
                "authors",
                "year",
                "venue",
                "status",
                "topic_tags",
                "priority",
                "link",
                "notes_file",
                "notion_url",
            ],
        )
        writer.writeheader()
        for row in rows:
            csv_row = dict(row)
            csv_row["topic_tags"] = "; ".join(row["topic_tags"])
            writer.writerow(csv_row)

    (survey_dir / "papers.json").write_text(
        json.dumps(rows, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def export_survey(config_path: Path) -> tuple[list[PageExport], list[str], list[str]]:
    config = json.loads(config_path.read_text(encoding="utf-8"))
    repo_dir = Path(__file__).resolve().parents[1]
    survey_dir = repo_dir / "surveys" / config["slug"]
    papers_dir = survey_dir / "papers"
    assets_dir = survey_dir / "assets"
    properties = config["properties"]
    warnings: list[str] = []
    skipped: list[str] = []

    root = load_page(config["page_id"], limit=100)
    view = get_record(root["recordMap"], "collection_view", config["view_id"])
    if not view:
        raise SyncWarning(f"Could not load collection view {config['view_id']}")

    row_ids = view.get("page_sort") or []

    if papers_dir.exists():
        shutil.rmtree(papers_dir)
    if assets_dir.exists():
        shutil.rmtree(assets_dir)
    papers_dir.mkdir(parents=True, exist_ok=True)
    assets_dir.mkdir(parents=True, exist_ok=True)

    exports: list[PageExport] = []
    seen_slugs: dict[str, int] = {}

    for row_id in row_ids:
        page_response = load_page(row_id, limit=500)
        page = get_record(page_response["recordMap"], "block", row_id)
        if not page:
            skipped.append(row_id)
            continue

        title = property_value(page, properties["title"]) or row_id
        base_slug = slugify(title, row_id[:8])
        seen_slugs[base_slug] = seen_slugs.get(base_slug, 0) + 1
        slug = base_slug if seen_slugs[base_slug] == 1 else f"{base_slug}-{seen_slugs[base_slug]}"

        metadata = {
            "authors": property_value(page, properties["authors"]),
            "year": property_value(page, properties["year"]),
            "venue": property_value(page, properties["venue"]),
            "status": property_value(page, properties["status"]),
            "priority": property_value(page, properties["priority"]),
        }
        link = property_value(page, properties["link"])
        tags = split_tags(property_value(page, properties["topic_tags"]))
        notes_file = f"papers/{slug}.md"
        export = PageExport(
            row_id=row_id,
            title=title,
            slug=slug,
            metadata=metadata,
            tags=tags,
            link=link,
            notion_url=note_url(row_id),
            notes_file=notes_file,
        )

        child_ids = page.get("content") or []
        body_lines = render_child_blocks(
            page_response["recordMap"],
            child_ids,
            slug,
            assets_dir,
            warnings,
        )
        write_paper_markdown(survey_dir, page, export, body_lines)
        exports.append(export)

    write_survey_readme(survey_dir, config["title"], exports, skipped)
    write_indexes(survey_dir, exports)
    return exports, skipped, warnings


def main(argv: list[str]) -> int:
    config_path = Path(argv[1]).resolve() if len(argv) > 1 else DEFAULT_CONFIG
    if not config_path.exists():
        print(f"Config not found: {config_path}", file=sys.stderr)
        return 2

    try:
        exports, skipped, warnings = export_survey(config_path)
    except SyncWarning as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(f"Exported {len(exports)} paper pages")
    if skipped:
        print(f"Skipped {len(skipped)} inaccessible rows:")
        for row_id in skipped:
            print(f"  - {row_id}")
    if warnings:
        print(f"Warnings ({len(warnings)}):")
        for warning in warnings:
            print(f"  - {warning}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

