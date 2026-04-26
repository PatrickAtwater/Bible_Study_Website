#!/usr/bin/env python3
"""
catalog_notion.py

Traverses the Notion workspace for all Revelation 6 study material.
Reads NOTION_TOKEN from secret.txt in the same directory.
Outputs notion_catalog.json — a full recursive index of every page and its content.

Strategy:
  1. Search broadly for "Revelation" to find all related pages.
  2. Among results, identify root-level pages (no Notion-page parent, or parent not in result set).
  3. Traverse all children of root pages recursively.
  4. Avoid duplicates via a visited set.
"""

import json
import time
from pathlib import Path

from notion_client import Client, APIResponseError

# ── Auth ───────────────────────────────────────────────────────────────────────
SECRET_FILE = Path(__file__).parent / "secret.txt"
NOTION_TOKEN = SECRET_FILE.read_text().strip()
notion = Client(auth=NOTION_TOKEN)

OUTPUT_FILE = Path(__file__).parent / "notion_catalog.json"

visited: set[str] = set()


# ── Helpers ────────────────────────────────────────────────────────────────────


def plain_text(rich_text_list: list) -> str:
    return "".join(item.get("plain_text", "") for item in rich_text_list)


def page_title(page_obj: dict) -> str:
    """Extract the title from a page or child_page block."""
    # child_page block form
    if "child_page" in page_obj:
        return page_obj["child_page"].get("title", "Untitled")
    # full page object form
    props = page_obj.get("properties", {})
    for prop in props.values():
        if prop.get("type") == "title":
            return plain_text(prop.get("title", [])) or "Untitled"
    return "Untitled"


def block_text(block: dict) -> str:
    """Return the plain text of a single block, with heading markers."""
    btype = block.get("type", "")
    data = block.get(btype, {})
    rich_text_types = {
        "paragraph",
        "heading_1",
        "heading_2",
        "heading_3",
        "bulleted_list_item",
        "numbered_list_item",
        "toggle",
        "quote",
        "callout",
        "code",
    }
    if btype in rich_text_types:
        text = plain_text(data.get("rich_text", []))
        if btype == "heading_1":
            return f"# {text}"
        if btype == "heading_2":
            return f"## {text}"
        if btype == "heading_3":
            return f"### {text}"
        return text
    return ""


def get_blocks(block_id: str) -> list:
    """Fetch all blocks for a page/block, handling Notion pagination."""
    results = []
    cursor = None
    while True:
        try:
            kwargs: dict = {"block_id": block_id, "page_size": 100}
            if cursor:
                kwargs["start_cursor"] = cursor
            resp = notion.blocks.children.list(**kwargs)
            results.extend(resp.get("results", []))
            if not resp.get("has_more"):
                break
            cursor = resp.get("next_cursor")
            time.sleep(0.15)
        except APIResponseError as e:
            print(f"    [block fetch error] {e}")
            break
    return results


def search_notion(query: str) -> list:
    """Return all page results matching query, handling pagination."""
    results = []
    cursor = None
    while True:
        kwargs: dict = {
            "query": query,
            "filter": {"value": "page", "property": "object"},
            "page_size": 100,
        }
        if cursor:
            kwargs["start_cursor"] = cursor
        resp = notion.search(**kwargs)
        results.extend(resp.get("results", []))
        if not resp.get("has_more"):
            break
        cursor = resp.get("next_cursor")
        time.sleep(0.15)
    return results


# ── Core recursion ─────────────────────────────────────────────────────────────


def catalog_page(page_id: str, depth: int = 0) -> dict | None:
    """Recursively catalog a page: fetch its content and all child pages."""
    if page_id in visited:
        return None
    visited.add(page_id)

    indent = "  " * depth

    # Fetch the page object for metadata
    try:
        page_obj = notion.pages.retrieve(page_id=page_id)
    except APIResponseError as e:
        print(f"{indent}[skip] {page_id} — {e}")
        return None

    title = page_title(page_obj)
    print(f"{indent}• {title}")

    # Fetch all blocks
    blocks = get_blocks(page_id)

    content_lines: list[str] = []
    child_page_ids: list[str] = []

    for block in blocks:
        btype = block.get("type", "")

        if btype == "child_page":
            child_page_ids.append(block["id"])
            continue

        if btype == "child_database":
            # Skip databases (unlikely to contain study notes)
            continue

        text = block_text(block)
        if text.strip():
            content_lines.append(text)

        # Recurse into toggle/callout children
        if block.get("has_children") and btype not in {"child_page", "child_database"}:
            child_blocks = get_blocks(block["id"])
            for cb in child_blocks:
                cb_text = block_text(cb)
                if cb_text.strip():
                    content_lines.append("  " + cb_text)
            time.sleep(0.05)

    entry: dict = {
        "id": page_id,
        "title": title,
        "depth": depth,
        "url": page_obj.get("url", ""),
        "content": "\n".join(content_lines),
        "child_pages": [],
    }

    for child_id in child_page_ids:
        time.sleep(0.15)
        child_entry = catalog_page(child_id, depth + 1)
        if child_entry:
            entry["child_pages"].append(child_entry)

    return entry


# ── Main ───────────────────────────────────────────────────────────────────────


def main() -> None:
    print("=" * 60)
    print("Notion Catalog Builder — Revelation 6 Study Material")
    print("=" * 60)

    # Search with multiple terms to ensure broad coverage
    search_terms = ["Revelation", "Revelation 6", "seal", "Four Horsemen"]
    all_pages: dict[str, dict] = {}

    for term in search_terms:
        print(f"\nSearching: '{term}'...")
        results = search_notion(term)
        print(f"  Found {len(results)} pages")
        for p in results:
            all_pages[p["id"]] = p

    print(f"\nTotal unique pages found: {len(all_pages)}")

    # Identify root pages: those whose parent is NOT another page in our result set
    result_ids = set(all_pages.keys())
    root_pages: list[dict] = []

    for page in all_pages.values():
        parent = page.get("parent", {})
        parent_type = parent.get("type", "")
        parent_page_id = parent.get("page_id", "").replace("-", "")

        # Root if: workspace-level, or parent page not in our result set
        if parent_type == "workspace":
            root_pages.append(page)
        elif parent_type == "page_id" and parent_page_id not in result_ids:
            root_pages.append(page)
        elif parent_type not in {"page_id", "block_id"}:
            root_pages.append(page)

    # Deduplicate roots
    seen_roots: set[str] = set()
    unique_roots: list[dict] = []
    for p in root_pages:
        if p["id"] not in seen_roots:
            seen_roots.add(p["id"])
            unique_roots.append(p)

    print(f"\nIdentified {len(unique_roots)} root page(s):")
    for p in unique_roots:
        print(f"  • {page_title(p)}")

    print("\nBeginning recursive catalog...\n")
    catalog: list[dict] = []

    for root_page in unique_roots:
        entry = catalog_page(root_page["id"], depth=0)
        if entry:
            catalog.append(entry)

    # Also catalog any remaining pages not yet visited
    print("\nCataloging any remaining uncatalogued pages...")
    for page in all_pages.values():
        if page["id"] not in visited:
            entry = catalog_page(page["id"], depth=0)
            if entry:
                catalog.append(entry)

    output = {
        "search_terms": search_terms,
        "total_pages_cataloged": len(visited),
        "catalog": catalog,
    }

    OUTPUT_FILE.write_text(json.dumps(output, indent=2, ensure_ascii=False))

    print("\n" + "=" * 60)
    print(f"✓ notion_catalog.json written")
    print(f"  Total pages cataloged: {len(visited)}")
    print(f"  Output: {OUTPUT_FILE}")
    print("=" * 60)


if __name__ == "__main__":
    main()
