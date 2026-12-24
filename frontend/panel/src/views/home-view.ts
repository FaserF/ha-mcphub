import { html, nothing, type TemplateResult } from "lit";
import {
  type AutoOverviewCallbacks,
  type AutoOverviewState,
  fmtNumber,
  fmtPercent,
  type HaRepoMeta,
  type OverviewHassApi,
  renderBentoKpiCard,
  renderConnectionPulse,
} from "@faserf/ha-ui";
import { extractMcpHubSnapshot } from "./domain-data";

/**
 * MCPHub Flagship Overview slot — rendered by HaPanelBase above
 * the automatic device & entity explorer (do not call renderAutoOverview here).
 */
export function renderHomeView(
  hass: OverviewHassApi | undefined,
  meta: HaRepoMeta,
  state: AutoOverviewState,
  _callbacks: AutoOverviewCallbacks,
): TemplateResult | typeof nothing {
  if (state.entities.length === 0) return nothing;
  const snap = extractMcpHubSnapshot(hass, state);
  return html`
    <section class="fp-root fp-overview-slot" aria-label="MCPHub gateway summary">
      <div class="fp-surface-card">
        <div class="fp-card-header">
          <div>
            <h2 class="fp-section-title">MCP Gateway Pulse</h2>
            <p class="fp-muted fp-subtitle">
              Connected MCP servers, exposed tool inventory, and round-trip latency for ${meta.name}.
            </p>
          </div>
          ${renderConnectionPulse(
            snap.gatewayOnline,
            snap.gatewayOnline ? "Gateway Online" : "Gateway Offline",
          )}
        </div>
        <div class="fp-kpi-grid">
          ${renderBentoKpiCard({
            label: "Connected Servers",
            value: `${fmtNumber(snap.connectedServers)} / ${fmtNumber(snap.totalServers)}`,
            delta: fmtPercent(snap.availabilityPct / 100),
            deltaTone: snap.availabilityPct >= 80 ? "pos" : snap.availabilityPct >= 50 ? "warn" : "neg",
          })}
          ${renderBentoKpiCard({
            label: "Total Tools",
            value: fmtNumber(snap.totalTools),
            sub: "registered tools",
            sparkline: snap.sparklineTools,
          })}
          ${renderBentoKpiCard({
            label: "Gateway Latency",
            value: snap.latencyMs !== null ? `${fmtNumber(snap.latencyMs)} ms` : "—",
            sub: "avg response",
            deltaTone: snap.latencyMs !== null && snap.latencyMs < 150 ? "pos" : "warn",
          })}
          ${renderBentoKpiCard({
            label: "Entities Healthy",
            value: fmtNumber(snap.availableCount),
            sub: `${fmtNumber(snap.unavailableCount)} unavailable`,
            deltaTone: snap.unavailableCount === 0 ? "pos" : "warn",
          })}
        </div>
      </div>
    </section>
  `;
}
