# 🛠️ MCP Manager: The Definitive Installation Guide

This guide describes how to install and synchronize 12 Model Context Protocol (MCP) servers across all your development environments on Windows.

## 📁 1. The Master Reference
The [mcp_master.json](file:///c:/Users/abdal/OneDrive%20-%20Ain%20Shams%20National%20University/Desktop/ahis%20project/mcp_master.json) file contains the canonical definitions. Use this to copy-paste into your tool-specific configs.

---

## ⚡ 2. Free Claude Proxy (Bypass Usage Costs)
To enable unlimited Claude Code via local Ollama:

### **One-Time Setup (Recommended)**
Run these in a PowerShell terminal:
```powershell
# Set persistent variables
[Environment]::SetEnvironmentVariable("ANTHROPIC_BASE_URL", "http://localhost:8082", "User")
[Environment]::SetEnvironmentVariable("ANTHROPIC_AUTH_TOKEN", "freecc", "User")
```
*Note: Restart your terminal, then just run `claude`.*

### **Temporary Session**
```powershell
$env:ANTHROPIC_BASE_URL="http://localhost:8082"; $env:ANTHROPIC_AUTH_TOKEN="freecc"; claude
```

---

## 🔧 3. IDE-Specific Installation

### **OpenCode (`opencode.jsonc`)**
OpenCode uses a strict schema. It requires:
1. `type: "local"`
2. `command` as a **single array** (e.g., `["npx", "-y", "pkg"]`)
3. `enabled: true`

### **Claude Code CLI (`.claude.json`)**
- Use `cmd /c` prefixes for `npx`, `pnpm`, or `uv`.
- Use official scopes:
  - `@modelcontextprotocol/server-sequential-thinking`
  - `@claude-flow/cli`

### **Antigravity / Codex (`.codex/config.toml`)**
Uses TOML format:
```toml
[mcp_servers.ruflo]
command = "cmd"
args = ["/c", "npx", "-y", "ruflo@latest", "mcp", "start"]
```

---

## 🩹 Help & Troubleshooting
- **Connection Closed:** Usually an invalid JSON format (check commas).
- **Tool Missing:** Run `/mcp` in the terminal to verify the server is listed.
- **Sequential Thinking failing:** Ensure you are using the official `@modelcontextprotocol` package name.
