import { customElement, state } from "lit/decorators.js";
import repoMeta from "virtual:ha-repo-meta";
import { haChartStyles, haFintechStyles, HaPanelBase, type HaRepoMeta } from "@faserf/ha-ui";
import { flagshipPanelStyles } from "./styles/panel-styles";
import { renderCustomView } from "./views/custom-view";
import { renderHomeView } from "./views/home-view";

@customElement("mcphub-panel")
export class HaIntegrationPanel extends HaPanelBase {
  static styles = [...HaPanelBase.baseStyles, haFintechStyles, haChartStyles, flagshipPanelStyles];

  @state() private _serverQuery = "";
  @state() private _serverChip = "all";
  @state() private _busyAction = "";
  @state() private _feedback: { tone: "ok" | "err"; message: string } | null = null;

  protected get repoMeta(): HaRepoMeta {
    return repoMeta;
  }

  private async _runService(
    key: string,
    domain: string,
    service: string,
    data?: Record<string, unknown>,
  ): Promise<void> {
    if (!this.hass?.callService) {
      this._feedback = { tone: "err", message: "Home Assistant service API is unavailable." };
      return;
    }
    this._busyAction = key;
    this._feedback = null;
    try {
      await this.hass.callService(domain, service, data);
      this._feedback = { tone: "ok", message: `Action ${domain}.${service} executed.` };
      await this._loadOverview();
    } catch (err) {
      this._feedback = {
        tone: "err",
        message: err instanceof Error ? err.message : `Failed to call ${domain}.${service}.`,
      };
    } finally {
      this._busyAction = "";
    }
  }

  protected renderHomeSection() {
    return renderHomeView(this.hass, repoMeta, this._overview, this.getOverviewCallbacks());
  }

  protected renderCustomSection() {
    return renderCustomView(repoMeta, this.hass, this._overview, {
      query: this._serverQuery,
      activeChip: this._serverChip,
      busyAction: this._busyAction,
      actionFeedback: this._feedback,
      onQueryChange: (q) => {
        this._serverQuery = q;
      },
      onChipChange: (chip) => {
        this._serverChip = chip;
      },
      onReload: () => {
        void this._loadOverview();
      },
      onCallService: (key, domain, service, data) => {
        void this._runService(key, domain, service, data);
      },
    });
  }
}
