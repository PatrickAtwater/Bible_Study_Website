import json
import os
from typing import Any

from mcp.server.fastmcp import FastMCP
from notion_client import APIResponseError, Client


NOTION_TOKEN = os.environ.get("NOTION_TOKEN")
if not NOTION_TOKEN:
    raise RuntimeError("Missing NOTION_TOKEN")

notion = Client(auth=NOTION_TOKEN)
mcp = FastMCP("notion", json_response=True)


def _as_text(value: Any) -> str:
    return json.dumps(value, indent=2, default=str)


@mcp.tool()
def notion_search(query: str) -> str:
    """Search pages and databases in Notion by text query."""
    if not query or not query.strip():
        raise ValueError("query is required")

    try:
        result = notion.search(query=query)
    except APIResponseError as error:
        return _as_text({"error": str(error), "code": getattr(error, "code", None)})
    except Exception as error:  # pragma: no cover
        return _as_text({"error": str(error)})

    return _as_text(result)


@mcp.tool()
def notion_get_page(page_id: str) -> str:
    """Fetch a Notion page by page ID."""
    if not page_id or not page_id.strip():
        raise ValueError("page_id is required")

    try:
        result = notion.pages.retrieve(page_id=page_id)
    except APIResponseError as error:
        return _as_text({"error": str(error), "code": getattr(error, "code", None)})
    except Exception as error:  # pragma: no cover
        return _as_text({"error": str(error)})

    return _as_text(result)


@mcp.tool()
def notion_get_block_children(block_id: str) -> str:
    """Fetch child blocks for a page or block."""
    if not block_id or not block_id.strip():
        raise ValueError("block_id is required")

    try:
        result = notion.blocks.children.list(block_id=block_id)
    except APIResponseError as error:
        return _as_text({"error": str(error), "code": getattr(error, "code", None)})
    except Exception as error:  # pragma: no cover
        return _as_text({"error": str(error)})

    return _as_text(result)


if __name__ == "__main__":
    mcp.run(transport="stdio")
