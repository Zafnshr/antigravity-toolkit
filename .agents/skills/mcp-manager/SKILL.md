---
name: mcp_manager
description: A comprehensive skill for managing Model Context Protocol (MCP) servers across multiple AI environments (Claude Code, OpenCode, Codex).
---

# 🛠️ MCP Manager Skill

This skill provides the authoritative configuration and management workflows for the AI toolchain on Windows.

## 📁 Key Files
- **Master Reference:** [mcp_master.json](file:///c:/Users/abdal/OneDrive%20-%20Ain%20Shams%20National%20University/Desktop/ahis%20project/mcp_master.json)
- **Claude Code CLI:** `C:\Users\abdal\.claude.json`
- **OpenCode:** `opencode.jsonc`
- **Codex / Antigravity:** `.codex/config.toml`

---

## 🚀 Free Claude Proxy (No Costs)
To use Claude Code with local models (via Ollama) and avoid usage bills, follow these environment setups:

### 1. Persistent Environment (Recommended)
Run these commands in PowerShell ONCE to set them permanently for your user account:
```powershell
[Environment]::SetEnvironmentVariable("ANTHROPIC_BASE_URL", "http://localhost:8082", "User")
[Environment]::SetEnvironmentVariable("ANTHROPIC_AUTH_TOKEN", "freecc", "User")
```
*Note: Restart your terminal/IDE after running this.*

### 2. Temporary Session
Run this to start a single session with the proxy:
```powershell
$env:ANTHROPIC_BASE_URL="http://localhost:8082"; $env:ANTHROPIC_AUTH_TOKEN="freecc"; claude
```

---

## 💻 Environment Specific Configurations

### 1. Claude Code Terminal
Use `cmd /c` wrappers for reliability and specify `"type": "http"` for remote URLs.
> [!IMPORTANT]
> Use `/mcp` to list servers and `/doctor` for diagnostics.

### 2. OpenCode CLI
Requires a strict minimalist schema.
- **`type`**: Must be `"local"` or `"remote"`.
- **`command`**: Must be an **array** of strings (including all arguments).
- **`enabled`**: Must be `true`.

### 3. Codex (Antigravity)
Uses TOML format. 
```toml
[mcp_servers.name]
command = "cmd"
args = ["/c", "npx", "-y", "package"]
```

---

## 🩹 Common Windows Troubleshooting
1. **Connection Closed:** Usually means a validation error in the JSON/TOML. Check for missing commas or quotes.
2. **Command Not Found:** Ensure you use the `cmd /c` prefix for `npx`, `pnpm`, or `uv` commands in the server definition.
3. **Sequential Thinking / Claude Flow:** Use the official `@modelcontextprotocol/` or `@claude-flow/` scoped packages for the latest stable versions.
