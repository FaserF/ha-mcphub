import { html, nothing, type TemplateResult } from "lit";
import {
  type AutoOverviewState,
  fmtNumber,
  fmtPercent,
  type HaRepoMeta,
  type OverviewHassApi,
  renderAreaTimeChartSvg,
  renderAsyncView,
  renderBarComparison,
  renderBentoKpiCard,
  renderConnectionPulse,
  renderDataTableOrCards,
  renderDonutChartSvg,
  renderHeroCard,
  renderSearchFilterBar,
  renderStatusPill,
} from "@faserf/ha-ui";
import { extractMcpHubSnapshot, filterMcpServers, type McpServerRow } from "./domain-data";

export interface McpHubCustomViewCallbacks {
  query: string;
  activeChip: string;
  busyAction: string;
  actionFeedback: { tone: "ok" | "err"; message: string } | null;
  onQueryChange: (q: string) => void;
  onChipChange: (chip: string) => void;
  onReload: () => void;
  onCallService: (key: string, domain: string, service: string, data?: Record<string, unknown>) => void;
}

/**
 * MCPHub Flagship Subpage — server health donut, latency chart,
 * tool breakdown, searchable server table, and live gateway actions.
 */
export function renderCustomView(
  meta: HaRepoMeta,
  hass: OverviewHassApi | undefined,
  overview: AutoOverviewState,
  cb: McpHubCustomViewCallbacks,
): TemplateResult {
  const snap = extractMcpHubSnapshot(hass, overview);
  const filtered = filterMcpServers(snap.servers, cb.query, cb.activeChip);

  const heroActions = html`
    <div class="fp-actions-row">
      ${renderConnectionPulse(snap.gatewayOnline, snap.gatewayOnline ? "Online" : "Offline")}
      <button
        type="button"
        class="fp-btn fp-btn-sm"
        ?disabled=${cb.busyAction === "clear_cache"}
        @click=${() => {
          if (snap.clearCacheEntityId) {
            cb.onCallService("clear_cache", "button", "press", { entity_id: snap.clearCacheEntityId });
          } else {
            cb.onCallService("clear_cache", "mcphub", "clear_cache");
          }
        }}
      >
        ${cb.busyAction === "clear_cache" ? "Clearing…" : "Clear Cache"}
      </button>
      <button
        type="button"
        class="fp-btn fp-btn-primary fp-btn-sm"
        ?disabled=${cb.busyAction === "discover_tools"}
        @click=${() => cb.onCallService("discover_tools", "mcphub", "discover_tools")}
      >
        ${cb.busyAction === "discover_tools" ? "Scanning…" : "Discover Tools"}
      </button>
    </div>
  `;

  return html`
    <div class="ha-tab-enter fp-root">
      ${renderHeroCard({
        eyebrow: `${meta.domain} gateway`,
        value: `${fmtNumber(snap.connectedServers)} / ${fmtNumber(snap.totalServers)} Servers`,
        subtitle: `${fmtNumber(snap.totalTools)} tools exposed • ${snap.latencyMs !== null ? `${fmtNumber(snap.latencyMs)} ms avg latency` : "latency pending"}`,
        badge: renderStatusPill(`v${meta.version}`, "accent"),
        actions: heroActions,
      })}

      ${cb.actionFeedback
        ? html`
            <div class="fp-banner ${cb.actionFeedback.tone === "ok" ? "fp-banner-ok" : "fp-banner-err"}" role="status">
              <span>${cb.actionFeedback.message}</span>
            </div>
          `
        : nothing}

      ${renderAsyncView(
        {
          loading: overview.loading && overview.entities.length === 0,
          error: overview.error,
          data: overview.entities,
          emptyHeading: "No MCPHub servers detected",
          emptyDescription: "Check the MCPHub gateway connection and trigger Discover Tools.",
          emptyActionLabel: "Retry",
        },
        {
          skeletonCount: 4,
          skeletonHeight: "3.25rem",
          onRetry: cb.onReload,
          onEmptyAction: cb.onReload,
          renderData: () => html`
            <div class="fp-kpi-grid">
              ${renderBentoKpiCard({
                label: "Connected",
                value: fmtNumber(snap.connectedServers),
                delta: fmtPercent(snap.availabilityPct / 100),
                deltaTone: snap.availabilityPct >= 80 ? "pos" : "warn",
                sub: `${fmtNumber(snap.disconnectedServers)} offline`,
              })}
              ${renderBentoKpiCard({
                label: "Total Servers",
                value: fmtNumber(snap.totalServers),
                sub: "configured upstreams",
              })}
              ${renderBentoKpiCard({
                label: "Exposed Tools",
                value: fmtNumber(snap.totalTools),
                sparkline: snap.sparklineTools,
                sub: "across active servers",
              })}
              ${renderBentoKpiCard({
                label: "Avg Latency",
                value: snap.latencyMs !== null ? `${fmtNumber(snap.latencyMs)} ms` : "—",
                sub: "gateway RTT",
                deltaTone: snap.latencyMs !== null && snap.latencyMs < 150 ? "pos" : "warn",
              })}
            </div>

            <div class="fp-analytics-grid">
              <div class="fp-surface-card">
                <h3 class="fp-section-title">Server Connectivity</h3>
                ${renderDonutChartSvg(snap.statusSegments, {
                  centerLabel: "Up",
                  centerValue: fmtPercent(snap.availabilityPct / 100),
                  size: 168,
                  formatValue: (v) => fmtNumber(v),
                  emptyHeading: "No server connectivity data",
                })}
              </div>
              <div class="fp-surface-card">
                <h3 class="fp-section-title">Latency Trend (ms)</h3>
                ${renderAreaTimeChartSvg(snap.latencySeries, {
                  title: "Recent gateway latency",
                  height: 168,
                  gradientId: "mcphub-latency",
                  formatValue: (v) => `${fmtNumber(v)} ms`,
                  emptyHeading: "Waiting for latency samples",
                })}
              </div>
            </div>

            ${snap.toolBreakdown.length > 0
              ? html`
                  <div class="fp-surface-card">
                    <h3 class="fp-section-title">Tools by Server</h3>
                    ${renderBarComparison(snap.toolBreakdown, {
                      maxItems: 6,
                      emptyHeading: "No tool inventory reported",
                    })}
                  </div>
                `
              : nothing}

            <div class="fp-surface-card">
              <div class="fp-card-header">
                <h3 class="fp-section-title">Upstream Servers</h3>
                <span class="fp-muted fp-num">${fmtNumber(filtered.length)} of ${fmtNumber(snap.servers.length)} shown</span>
              </div>
              ${renderSearchFilterBar({
                query: cb.query,
                placeholder: "Filter MCP servers…",
                onQueryChange: cb.onQueryChange,
                activeChip: cb.activeChip,
                onChipChange: cb.onChipChange,
                chips: [
                  { id: "all", label: "All", count: snap.servers.length },
                  { id: "connected", label: "Connected", count: snap.connectedServers },
                  { id: "offline", label: "Offline", count: snap.disconnectedServers },
                  { id: "enabled", label: "Enabled", count: snap.servers.filter((s) => s.enabled).length },
                ],
              })}

              ${filtered.length === 0
                ? html`<faserf-empty-state heading="No matching MCP servers" description="Adjust your search query or chip filter."></faserf-empty-state>`
                : renderDataTableOrCards<McpServerRow>(
                    filtered,
                    [
                      {
                        key: "name",
                        label: "Server",
                        render: (row) => html`<strong>${row.name}</strong>`,
                      },
                      {
                        key: "status",
                        label: "Status",
                        render: (row) =>
                          renderStatusPill(row.connected ? "Connected" : "Offline", row.connected ? "pos" : "neg"),
                      },
                      {
                        key: "tools",
                        label: "Tools",
                        render: (row) => html`<span class="fp-num">${fmtNumber(row.toolCount)}</span>`,
                      },
                      {
                        key: "latency",
                        label: "Latency",
                        render: (row) =>
                          html`<span class="fp-num">${row.latencyMs !== null ? `${fmtNumber(row.latencyMs)} ms` : "—"}</span>`,
                      },
                      {
                        key: "actions",
                        label: "Actions",
                        render: (row) => html`
                          <div class="fp-actions-row">
                            <button
                              type="button"
                              class="fp-btn fp-btn-sm"
                              ?disabled=${cb.busyAction === `reload:${row.id}`}
                              @click=${() => {
                                if (row.reloadEntityId) {
                                  cb.onCallService(`reload:${row.id}`, "button", "press", {
                                    entity_id: row.reloadEntityId,
                                  });
                                } else {
                                  cb.onCallService(`reload:${row.id}`, "mcphub", "reload_server", {
                                    server_name: row.id,
                                  });
                                }
                              }}
                            >
                              Reload
                            </button>
                            ${row.switchEntityId
                              ? html`
                                  <button
                                    type="button"
                                    class="fp-btn fp-btn-sm"
                                    ?disabled=${cb.busyAction === `toggle:${row.id}`}
                                    @click=${() =>
                                      cb.onCallService(`toggle:${row.id}`, "switch", "toggle", {
                                        entity_id: row.switchEntityId,
                                      })}
                                  >
                                    ${row.enabled ? "Disable" : "Enable"}
                                  </button>
                                `
                              : nothing}
                          </div>
                        `,
                      },
                    ],
                    (row) => html`
                      <div class="fp-mobile-card">
                        <div class="fp-mobile-row">
                          <strong>${row.name}</strong>
                          ${renderStatusPill(row.connected ? "Connected" : "Offline", row.connected ? "pos" : "neg")}
                        </div>
                        <div class="fp-mobile-row fp-muted fp-num">
                          <span>${fmtNumber(row.toolCount)} tools</span>
                          <span>${row.latencyMs !== null ? `${fmtNumber(row.latencyMs)} ms` : "—"}</span>
                        </div>
                        <div class="fp-actions-row">
                          <button
                            type="button"
                            class="fp-btn fp-btn-sm"
                            aria-label=${`Reload ${row.name}`}
                            ?disabled=${cb.busyAction === `reload:${row.id}`}
                            @click=${() => {
                              if (row.reloadEntityId) {
                                cb.onCallService(`reload:${row.id}`, "button", "press", {
                                  entity_id: row.reloadEntityId,
                                });
                              } else {
                                cb.onCallService(`reload:${row.id}`, "mcphub", "reload_server", {
                                  server_name: row.id,
                                });
                              }
                            }}
                          >
                            Reload
                          </button>
                          ${row.switchEntityId
                            ? html`
                                <button
                                  type="button"
                                  class="fp-btn fp-btn-sm"
                                  aria-label=${`${row.enabled ? "Disable" : "Enable"} ${row.name}`}
                                  ?disabled=${cb.busyAction === `toggle:${row.id}`}
                                  @click=${() =>
                                    cb.onCallService(`toggle:${row.id}`, "switch", "toggle", {
                                      entity_id: row.switchEntityId,
                                    })}
                                >
                                  ${row.enabled ? "Disable" : "Enable"}
                                </button>
                              `
                            : nothing}
                        </div>
                      </div>
                    `,
                  )}
            </div>

            <div class="fp-surface-card">
              <h3 class="fp-section-title">Gateway Diagnostics</h3>
              <div class="fp-kv-grid">
                <div class="fp-kv-item">
                  <span class="fp-kv-label">Registered Entities</span>
                  <span class="fp-kv-value">${fmtNumber(overview.entities.length)}</span>
                </div>
                <div class="fp-kv-item">
                  <span class="fp-kv-label">Healthy</span>
                  <span class="fp-kv-value">${fmtNumber(snap.availableCount)}</span>
                </div>
                <div class="fp-kv-item">
                  <span class="fp-kv-label">Unavailable</span>
                  <span class="fp-kv-value">${fmtNumber(snap.unavailableCount)}</span>
                </div>
                <div class="fp-kv-item">
                  <span class="fp-kv-label">Platforms</span>
                  <span class="fp-kv-value">${fmtNumber(Object.keys(snap.platformCounts).length)}</span>
                </div>
              </div>
            </div>
          `,
        },
      )}
    </div>
  `;
}
