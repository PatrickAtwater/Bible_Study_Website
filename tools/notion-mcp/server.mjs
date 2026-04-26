import { McpServer, StdioServerTransport } from '@modelcontextprotocol/server';
import { Client as NotionClient } from '@notionhq/client';
import * as z from 'zod/v4';

if (!process.env.NOTION_TOKEN) {
  throw new Error('Missing NOTION_TOKEN');
}

const notion = new NotionClient({
  auth: process.env.NOTION_TOKEN,
});

const server = new McpServer({
  name: 'notion',
  version: '0.1.0',
});

function textResult(value) {
  return {
    content: [
      {
        type: 'text',
        text: typeof value === 'string' ? value : JSON.stringify(value, null, 2),
      },
    ],
  };
}

function errorResult(error) {
  return {
    content: [
      {
        type: 'text',
        text: JSON.stringify(
          {
            error: error instanceof Error ? error.message : String(error),
          },
          null,
          2
        ),
      },
    ],
    isError: true,
  };
}

server.registerTool(
  'notion_search',
  {
    description: 'Search pages and databases in Notion by text query.',
    inputSchema: z.object({
      query: z.string().min(1).describe('Search text'),
    }),
  },
  async ({ query }) => {
    try {
      const result = await notion.search({ query });
      return textResult(result);
    } catch (error) {
      return errorResult(error);
    }
  }
);

server.registerTool(
  'notion_get_page',
  {
    description: 'Fetch a Notion page by page ID.',
    inputSchema: z.object({
      pageId: z.string().min(1).describe('Notion page ID'),
    }),
  },
  async ({ pageId }) => {
    try {
      const result = await notion.pages.retrieve({ page_id: pageId });
      return textResult(result);
    } catch (error) {
      return errorResult(error);
    }
  }
);

server.registerTool(
  'notion_get_block_children',
  {
    description: 'Fetch the child blocks for a page or block.',
    inputSchema: z.object({
      blockId: z.string().min(1).describe('Page ID or block ID'),
    }),
  },
  async ({ blockId }) => {
    try {
      const result = await notion.blocks.children.list({ block_id: blockId });
      return textResult(result);
    } catch (error) {
      return errorResult(error);
    }
  }
);

const transport = new StdioServerTransport();
await server.connect(transport);