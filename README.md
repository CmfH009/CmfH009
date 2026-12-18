<div align="center">

# Carson Haynes
### Founder & Lead Security Engineer · AI Systems, 3D Spatial & Agentic Infrastructure
**Remote** · [Orbit Security](https://orbit-security.pages.dev/)

[![GitHub followers](https://img.shields.io/github/followers/CmfH009?label=Follow&style=flat-square&color=3b82f6)](https://github.com/CmfH009)
[![Orbit Security](https://img.shields.io/badge/Flagship-Orbit%20Security%20v1.4.0-10b981?style=flat-square)](https://orbit-security.pages.dev/)
[![Stack: Python | Go | JS/TS](https://img.shields.io/badge/Core-Python%20%7C%20Go%20%7C%20JS%20%7C%20TS-8b5cf6?style=flat-square)](#-technical-stack--core-competencies)

*Building deterministic AI infrastructure, interactive 3D spatial tools, and autonomous security platforms backed by static analysis and hermetic TDD.*

---

</div>

## Featured Engineering & AI Systems

### [Orbit Security (`v1.4.0`)](https://github.com/CmfH009/Orbit-Security) — External Attack Surface Management & Threat Intelligence
> **Founder & Lead Security Engineer** · [Live DoH Scanner](https://orbit-security.pages.dev/) · [Sample Audit PDF](https://github.com/CmfH009/Orbit-Security/blob/main/sample_audit.pdf) · [Curated Security Resources](https://github.com/CmfH009/Orbit-Security/blob/main/docs/SECURITY_RESOURCES.md) · `pip install orbit-security`
- **Core EASM Engine (`110` Python modules, `1,314+` pytest cases across `145` test files)**: Published to PyPI via OIDC with dual-licensing (`AGPL-3.0-or-later` / offline **Ed25519** commercial keys). Detects dangling CNAME takeovers (**52 SaaS providers / 76 fingerprints**), RFC 7489 DMARC/SPF/CAA spoofing, `crt.sh` CT shadow certs (`--tls-ct`), passive CMS KEV exposure (`--cms-kev`), and exposed `.env`/`.git` assets at a **4.06s median active audit**.
- **Post-Quantum TLS & Multi-Feed Triage**: Hybrid `X25519MLKEM768` TLS + **CNSA 2.0** crypto-agility checks and `orbit-security triage` fusing **NIST LEV, CISA SSVC, OSV, and ENISA EUVD**. Replaying exploitability grading over 52 audits separated **447/514 findings (87%)** as hygiene noise.
- **Edge Scanner, CI/CD & Connectors**: Zero-backend RFC-8484 DoH browser scanner (`100/100 Grade A+` headers), composite GitHub Action (`CmfH009/Orbit-Security@v1.4.0`) with SARIF 2.1.0 export, `ast_sentinel` (`ROE-EGRESS-001`, 0 violations), native **MainWP 1.4.0** plugin, BIND/Terraform fixpacks, Stripe Checkout + white-label ReportLab PDFs, and Microgravity patch synthesis.

### Studio 1 — Browser 3D Spatial Planner, Object Studio & AI Agent Co-Builder
> **Three.js / Rapier3D WASM / Vite (`87` JS modules, `694` passing Vitest tests across `94` test files)**
- **3D Spatial Planner**: Interactive browser 3D room planner with a live 2D/3D split-view floorplan editor, polygon/angled-wall rooms, 11 offline CC0 PBR material sets with GPU disposal, 5-phase astronomical lighting, 20 curated CC0 GLB models, live X/Y/Z section cuts, and Rapier3D WASM physics.
- **Direct-Manipulation 3D Object Studio & Agent Engine**: 64-part hierarchies, pivot points, 3D transform gizmos (raycast picking, grid/face snapping, batched undo), and IndexedDB Asset Vault persistence verified via an external **Blender 5.3 GLB round-trip gate**, paired with a deterministic `studioCommandProtocol` JSON agent engine.

### [Microgravity (`mg`)](https://github.com/CmfH009/microgravity) — Autonomous AI Agent CLI & Swarm Runtime
> **Concurrent Go Agent CLI (`303` Go files, `602` Go tests across `133` test files)**
- **Model Context Protocol (MCP)**: Dynamic MCP auto-discovery (`mg mcp discover`), stdio JSON-RPC serving (`mg mcp serve`), and `defer_loading` + `tool_search` MCP retrieval.
- **Unified Local/Cloud Routing & Studio TUI v2**: Offline Ollama/GGUF/OpenAI-compatible failover to Gemini with HF Hub GGUF quantization discovery, **Bubble Tea Studio TUI v2** (deadlock-free `Esc`, `Ctrl+S` sessions, `/rewind`, inline diff approval), AST pruning (`mg compress`), semantic memory, worktree swarms (`mg swarm`), and Docker/Moby sandboxes.

### Nova Virtual Brain (`nova-brain`), HyperNote & Polyarch
- **Nova Virtual Brain (`115` Python modules, `1,048` pytest tests)**: Always-awake local AI cognitive runtime & Win32 daemon supervisor with P-Core/E-Core affinity, ACPI thermal/memory governors, local Ollama routing, SQLite WAL event blackboards, and Ebbinghaus episodic memory consolidation.
- **HyperNote & Polyarch**: Sub-10ms SQLite FTS5 BM25 + vector hybrid RAG over FastMCP and a 3-tier adversarial multi-agent diff verification engine.

---

## Technical Stack & Core Competencies

| Domain | Technologies & Frameworks |
| :--- | :--- |
| **AI & Autonomous Systems** | Model Context Protocol (MCP, `defer_loading` / `tool_search`), Multi-Agent Swarms, Local/Cloud Routing (Ollama/Gemma/GGUF, Gemini/Vertex), Hybrid RAG (SQLite FTS5 + Vector), Episodic Memory Consolidation, AST Compression |
| **Security & AppSec** | EASM, Dangling DNS / Subdomain Takeover, RFC 7489 DMARC/SPF/CAA, Post-Quantum TLS (`X25519MLKEM768`) & CNSA 2.0, NIST LEV / CISA SSVC / OSV / ENISA EUVD, SARIF 2.1.0, AST Static Analysis, Offline Ed25519 |
| **Languages & 3D Web** | Python (3.13/3.14), Go (Golang), JavaScript (ES Modules), TypeScript, SQL, PowerShell, Bash, Three.js (WebGL), Rapier3D WASM, Blender GLB |
| **Systems & Infrastructure** | GitHub Actions CI/CD, PyPI OIDC, Cloudflare Pages, FastAPI/SSE, SQLite WAL, Win32 Supervision & ACPI Governors, Stripe Checkout & Webhooks, Docker/Moby, Pytest, Vitest, Bubble Tea TUI, FastMCP |

---

## GitHub Telemetry

<div align="center">

<img src="https://github-readme-stats.vercel.app/api?username=CmfH009&show_icons=true&theme=tokyonight&hide_border=true&count_private=true" alt="Carson's GitHub Stats" height="165" />
<img src="https://github-readme-stats.vercel.app/api/top-langs/?username=CmfH009&layout=compact&theme=tokyonight&hide_border=true" alt="Top Languages" height="165" />

</div>

---

<sub>*Personal hobby outside core AI & security engineering: indie game & 3D graphics prototyping (Godot 4, WebGL/Three.js, custom shaders).*</sub>
