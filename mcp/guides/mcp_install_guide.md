# MCP Installation Guide

Give this guide and the `mcp_bundle_all.json` file to another AI model to help it install these tools.

## 1. Claude Desktop
Copy the contents of `mcp_bundle_all.json` and merge them into your `claude_desktop_config.json`.
- **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`
- **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`

## 2. Claude Code
Run the following command for each MCP:
```bash
claude config mcp <name> "<command>" <args>
```
*Note: For remote servers, use the URL instead.*

## 3. OpenCode / Antigravity
Open `opencode.jsonc` in the project root and add the MCP definitions under the `"mcp"` key.
For Antigravity, you can also add them to `.codex/config.toml` under `[mcp_servers]`.

## 4. Codex
Add the following to your `.codex/config.toml`:
```toml
[mcp_servers.shadcn]
command = "npx"
args = ["shadcn@latest", "mcp"]

# Repeat for other servers following the TOML format
```

## 5. Cursor
Open Cursor Settings > Features > MCP Servers and click "Add New MCP Server".
- Use `uvx idea-reality-mcp` for the `idea-reality` tool.
- Use `https://mcp.supabase.com/mcp` for Supabase.

> [!WARNING]
> Some MCPs require API keys. The keys in the bundle were extracted from the current project. Ensure you have the right permissions to use them in a new environment.
