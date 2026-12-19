<!-- readme:header-start -->
<!-- ha-marketplace:exclude-start -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=03a9f4&height=200&section=header&text=MCPHub%20Gateway&fontSize=44&fontColor=ffffff&fontAlignY=40&desc=Home%20Assistant%20custom%20integration%20for%20MCPHub%20-%20Model%20Context%20Protocol%20gateway%20and%20dynam...&descAlignY=68&descSize=18" alt="MCPHub Gateway Banner" width="100%">
</p>
<!-- ha-marketplace:exclude-end -->

# MCPHub Gateway

<!-- ha-marketplace:exclude-start -->
[![CI](https://github.com/FaserF/ha-mcphub/actions/workflows/ci.yml/badge.svg)](https://github.com/FaserF/ha-mcphub/actions/workflows/ci.yml)
[![Downloads (Current release)](https://img.shields.io/github/downloads/FaserF/ha-mcphub/latest/mcphub.zip?label=Downloads%20(Current%20release)&style=flat-square)](https://github.com/FaserF/ha-mcphub/releases)
[![GitHub Release](https://img.shields.io/github/v/release/FaserF/ha-mcphub?style=flat-square)](https://github.com/FaserF/ha-mcphub/releases)
[![License](https://img.shields.io/github/license/FaserF/ha-mcphub.svg?style=flat-square)](LICENSE)
[![Home Assistant Marketplace (fka HACS)](https://img.shields.io/badge/HA-Marketplace-blue.svg?style=flat-square)](https://my.home-assistant.io/redirect/marketplace_repository/?repository=FaserF/ha-mcphub&category=integration)
[![Add to Home Assistant](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=mcphub)
[![Documentation](https://img.shields.io/badge/docs-Astro_Starlight-blue.svg?style=flat-square)](https://faserf.github.io/ha-mcphub/)
<!-- ha-marketplace:exclude-end -->

Home Assistant custom integration for MCPHub - Model Context Protocol gateway and dynamic tool entities

## 🧭 Quick Links

| | | | |
| :--- | :--- | :--- | :--- |
| [📖 Docs](https://faserf.github.io/ha-mcphub/) | [✨ Features](#-features) | [📦 Installation](#-installation) | [🐛 Issues](https://github.com/FaserF/ha-mcphub/issues) |
| [🏠 All HA Projects](https://fabiseitz.de/ha) | [🤝 Contributing](#-contributing) | [❤️ Support](#-support-this-project) | [📄 License](#-license) |
<!-- readme:header-end -->

<!-- readme:docs-start -->
## 📖 Documentation & Guides

> Browse the interactive documentation UI at **[https://faserf.github.io/ha-mcphub/](https://faserf.github.io/ha-mcphub/)** — featuring full-text search, dark/light mode, configuration guides, and FAQ.

[🛡️ Security](https://faserf.github.io/ha-mcphub/security/)
<!-- readme:docs-end -->

<!-- readme:custom-start -->
A Home Assistant custom integration for **MCPHub** — the central Model Context Protocol (MCP) gateway, router, and control plane.

Dynamically maps all your registered MCP servers into dedicated, first-class Home Assistant devices, generates native sensors, switches, and action buttons for zero-parameter tools, and exposes the full catalog of over 750 tools to Home Assistant automations, scripts, and voice agents.

---

## 🌟 Key Architecture & Capabilities

### 1. 🌐 Central Gateway Hub & Telemetry

- **Gateway Device**: Creates a master device representing the MCPHub control plane.
- **Real-Time Health Monitoring**: Tracks roundtrip API response latency in milliseconds (`sensor.mcphub_gateway_latency`).
- **Fleet Statistics**: Tracks connected servers, total registered servers, and aggregate tool catalog counts in real-time.
- **Cache Management**: Instantly purge tool discovery and schema caches (`button.mcphub_gateway_clear_cache`).

### 2. 🧩 Server Device Mapping

Every registered MCP server selected during setup (e.g. `github`, `slack`, `rocketchat`, `postgres`, `sqlite`, `filesystem`, `brave-search`, etc.) is dynamically mapped into its own **dedicated Home Assistant Device** with:

- **Software Version & Transport Mode**: Displays real firmware/software versions and protocol transport (`STDIO`, `STREAMABLE-HTTP`, `SSE`).
- **Web UI Visit Shortcut**: Direct link to the service dashboard if available.
- **Per-Server Online Connectivity**: Binary sensor (`binary_sensor.mcphub_<server>_online`) reflecting live MCPHub heartbeat.
- **Server Lifecycle Switch**: Power switch (`switch.mcphub_<server>_enabled`) to enable or disable individual MCP servers on demand without container restarts.
- **Service Restart Button**: Action button (`button.mcphub_<server>_restart_reload`) triggering an immediate process reconnect.

### 3. ⚡ Autonomous Zero-Parameter Tool Transformation

MCPHub integration scans the JSON schemas of all registered tools and **automatically synthesizes native Home Assistant entities**:

- **Diagnostic & Query Sensors**: Tools like `get_status`, `get_stats`, `overview`, `health_check`, `top_stories`, or `list_tables` that take zero required parameters are automatically instantiated as live state sensors with tool schemas in their attributes.
- **Action & Routine Buttons**: Tools like `reboot`, `restart`, `clear_cache`, `flush`, `wake_on_lan`, or `sync` that take zero required parameters are automatically synthesized as one-click action buttons.

### 4. 🛡️ Conflict & Native Integration Guardrails

MCPHub actively inspects your Home Assistant setup and prevents duplicate entities:

- **Smart Conflict Warning**: During the Setup Flow and Options Flow, servers already covered by native integrations (such as `ha-omniroute`, `ha-shielddns`, `ha-komodo`, `ha-openwrt`, `ha-paseo`, `ha-jules`, or `home-assistant`) are clearly flagged (`⚠️ (Native Integration)`) and unselected by default.
- **Future-Proof Auto-Import Toggle**: Choose whether newly registered servers in MCPHub should be automatically provisioned as Home Assistant devices or require manual selection.

---

<!-- ha-marketplace:exclude-start -->
## 🚀 Installation

### Option 1: Home Assistant Marketplace (fka HACS) (Recommended)

1. Open **Home Assistant Marketplace (fka HACS)** in your Home Assistant.
2. Click the three dots in the upper right corner and select **Custom repositories**.
3. Add `https://github.com/FaserF/ha-mcphub` with category **Integration**.
4. Search for **MCPHub Gateway** and click **Download**.
5. Restart Home Assistant.

### Option 2: Manual Installation

1. Download the latest release `.zip` from the [Releases page](https://github.com/FaserF/ha-mcphub/releases).
2. Extract and copy the `custom_components/mcphub/` directory into your Home Assistant `/config/custom_components/` folder.
3. Restart Home Assistant.

---
<!-- ha-marketplace:exclude-end -->

## ⚙️ Configuration

1. In Home Assistant, navigate to **Settings > Devices & Services > Add Integration**.
2. Search for **MCPHub Gateway**.
3. Enter your connection details:
   - **MCPHub Base URL**: e.g. `http://homeassistant.local:3000` or `http://localhost:3000`
   - **Bearer API Key**: Your MCPHub authorization token (e.g. `mcphub_...`)
   - **Default Tool Group**: Fallback routing group (default: `$smart`)
4. In the **Select MCP Servers** step, check the servers you want to expose as Home Assistant devices.

### Options Flow Settings

Click **Configure** on the MCPHub integration card to:

- Adjust polling interval (seconds).
- Switch the default smart routing group.
- Toggle automatic import for newly discovered MCP servers.
- Reconfigure enabled/disabled server devices.

---

## 🛠️ Service & Action Reference

### `mcphub.call_tool`

Execute any tool across any registered MCP server or `$smart` routing group with full JSON response support.

```yaml
action: mcphub.call_tool
data:
  server: "github"
  tool_name: "github-get_issue"
  arguments:
    owner: "home-assistant"
    repo: "core"
    issue_number: 12345
response_variable: issue_result
```

### `mcphub.discover_tools`

Dynamically inspect and query tool catalogs and parameter definitions for a specific server or smart routing group.

```yaml
action: mcphub.discover_tools
data:
  server_or_group: "$smart"
response_variable: catalog
```

### `mcphub.reload_server`

Instruct MCPHub to restart and reconnect an MCP server connection.

```yaml
action: mcphub.reload_server
data:
  server_name: "postgres"
```

### `mcphub.toggle_server`

Toggle an MCP server between enabled and disabled in MCPHub.

```yaml
action: mcphub.toggle_server
data:
  server_name: "steam"
```

### `mcphub.clear_cache`

Flush all cached tool schemas and routing caches.

```yaml
action: mcphub.clear_cache
```

---

## 📄 License

MIT © [Fabian Seitz](https://github.com/FaserF)
<!-- readme:custom-end -->

<!-- readme:install-start -->
<!-- ha-marketplace:exclude-start -->
## 📦 Installation

### Home Assistant Marketplace (fka HACS) (Recommended)

1. Open **Home Assistant Marketplace** (or **HACS**) in Home Assistant.
2. Search for **ha-mcphub** (or add `https://github.com/FaserF/ha-mcphub` as a custom repository).
3. Download the integration and restart Home Assistant.
4. Add the integration via **Settings → Devices & Services → Add Integration** (`mcphub`).

> 💡 **Browse all FaserF Home Assistant integrations & add-ons:** [https://fabiseitz.de/ha](https://fabiseitz.de/ha)

<!-- ha-marketplace:exclude-end -->
<!-- readme:install-end -->

<!-- readme:support-start -->
## ❤️ Support This Project

> I maintain this project in my **free time** — bug hunting, new features, and testing on real hardware. Every donation helps keep open-source projects independent and 100% free.

<div align="center">

[![GitHub Sponsors](https://img.shields.io/badge/Sponsor%20on-GitHub-%23EA4AAA?style=for-the-badge&logo=github-sponsors&logoColor=white)](https://github.com/sponsors/FaserF)&nbsp;&nbsp;
[![PayPal](https://img.shields.io/badge/Donate%20via-PayPal-%2300457C?style=for-the-badge&logo=paypal&logoColor=white)](https://paypal.me/FaserF)

</div>

More sponsorship options: [https://fabiseitz.de/sponsor.html](https://fabiseitz.de/sponsor.html)
<!-- readme:support-end -->

<!-- readme:footer-start -->
## 🤖 Autonomous Agent Commands

Interact with `faserf-hermes-agent[bot]` in issues and pull requests:

- `@faserf-hermes-agent review` — Request an on-demand automated code review.
- `@faserf-hermes-agent resolve` — Request autonomous investigation and bugfix PR generation.
- `@faserf-hermes-agent help` — Display supported commands and capabilities.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome via the [issues page](https://github.com/FaserF/ha-mcphub/issues).

## 📄 License

Distributed under the [MIT License](LICENSE).
<!-- readme:footer-end -->
