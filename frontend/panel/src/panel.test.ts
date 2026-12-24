import { describe, expect, it } from "vitest";
import { resolveAsyncViewState, resolveInitialPanelRoute } from "@faserf/ha-ui";
import { extractMcpHubSnapshot, filterMcpServers } from "./views/domain-data";

describe("ha-mcphub flagship panel", () => {
  it("resolves initial panel route", () => {
    expect(resolveInitialPanelRoute({ startTab: "overview" }, "")).toEqual({
      tab: "overview",
      sysTab: "config",
    });
  });

  it("extracts gateway KPIs and server rows", () => {
    const overview = {
      entities: [
        { entity_id: "sensor.mcphub_connected_servers", platform: "sensor" },
        { entity_id: "sensor.mcphub_total_servers", platform: "sensor" },
        { entity_id: "sensor.mcphub_total_tools", platform: "sensor" },
        { entity_id: "sensor.mcphub_latency_ms", platform: "sensor" },
        { entity_id: "binary_sensor.mcphub_connected_github", platform: "binary_sensor" },
        { entity_id: "switch.mcphub_enable_github", platform: "switch" },
        { entity_id: "button.mcphub_reload_github", platform: "button" },
      ],
      devices: {},
      query: "",
      platformFilter: "all",
      expandedEntityIds: {},
    };
    const hass = {
      states: {
        "sensor.mcphub_connected_servers": { entity_id: "sensor.mcphub_connected_servers", state: "1", attributes: {} },
        "sensor.mcphub_total_servers": { entity_id: "sensor.mcphub_total_servers", state: "2", attributes: {} },
        "sensor.mcphub_total_tools": { entity_id: "sensor.mcphub_total_tools", state: "42", attributes: {} },
        "sensor.mcphub_latency_ms": { entity_id: "sensor.mcphub_latency_ms", state: "38", attributes: {} },
        "binary_sensor.mcphub_connected_github": {
          entity_id: "binary_sensor.mcphub_connected_github",
          state: "on",
          attributes: { tools_count: 42, latency_ms: 35 },
        },
        "switch.mcphub_enable_github": { entity_id: "switch.mcphub_enable_github", state: "on", attributes: {} },
        "button.mcphub_reload_github": { entity_id: "button.mcphub_reload_github", state: "unknown", attributes: {} },
      },
    };

    const snap = extractMcpHubSnapshot(hass, overview);
    expect(snap.connectedServers).toBe(1);
    expect(snap.totalServers).toBe(2);
    expect(snap.totalTools).toBe(42);
    expect(snap.latencyMs).toBe(38);
    expect(snap.servers).toHaveLength(1);
    expect(filterMcpServers(snap.servers, "git", "connected")).toHaveLength(1);
    expect(filterMcpServers(snap.servers, "git", "offline")).toHaveLength(0);
  });

  it("resolves all 4 async view states", () => {
    expect(resolveAsyncViewState({ loading: true, data: [] }).status).toBe("loading");
    expect(resolveAsyncViewState({ loading: false, error: "Boom", data: [] }).status).toBe("error");
    expect(resolveAsyncViewState({ loading: false, data: [] }).status).toBe("empty");
    expect(resolveAsyncViewState({ loading: false, data: [1] }).status).toBe("data");
  });
});
