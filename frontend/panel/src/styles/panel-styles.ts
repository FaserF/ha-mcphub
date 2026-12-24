import { css } from "lit";

/**
 * Shared Flagship Panel styles backed strictly by @faserf/tokens v10.0.0.
 * - Zero hardcoded hex/rgb/oklch colors
 * - Solid 3-tier surfaces on data cards, KPI tiles, and tables (no glass blur on content)
 * - Fluid clamp() typography, tabular-nums, 44px tap targets, logical properties, @container grids
 */
export const flagshipPanelStyles = css`
  svg text {
    fill: var(--primary-text-color);
  }

  .fp-root {
    container-type: inline-size;
    display: flex;
    flex-direction: column;
    gap: 1rem;
    min-inline-size: 0;
  }

  .fp-overview-slot {
    margin-block-end: 1rem;
  }

  .fp-section-title {
    margin: 0;
    font-size: clamp(0.95rem, 0.88rem + 0.35vw, 1.15rem);
    font-weight: 650;
    letter-spacing: -0.015em;
    color: var(--faserf-text);
  }

  .fp-muted {
    color: var(--faserf-text-muted);
    font-size: clamp(0.78rem, 0.74rem + 0.15vw, 0.86rem);
  }

  .fp-subtitle {
    margin: 0.15rem 0 0;
  }

  .fp-num {
    font-variant-numeric: tabular-nums;
  }

  .fp-kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 0.75rem;
  }

  @container (max-width: 920px) {
    .fp-kpi-grid {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }

  @container (max-width: 440px) {
    .fp-kpi-grid {
      grid-template-columns: minmax(0, 1fr);
    }
  }

  .fp-analytics-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 0.875rem;
  }

  @container (max-width: 820px) {
    .fp-analytics-grid {
      grid-template-columns: minmax(0, 1fr);
    }
  }

  .fp-surface-card {
    background: var(--faserf-surface);
    border: 1px solid var(--faserf-border-strong);
    border-radius: var(--faserf-radius-lg, 1rem);
    padding: 1rem;
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
    min-inline-size: 0;
    box-shadow: var(--faserf-shadow-1, none);
  }

  .fp-surface-inset {
    background: var(--faserf-surface-2, var(--faserf-surface));
    border: 1px solid var(--faserf-border);
    border-radius: var(--faserf-radius-md, 0.75rem);
    padding: 0.75rem;
  }

  .fp-card-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem;
    flex-wrap: wrap;
  }

  .fp-actions-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    align-items: center;
  }

  .fp-btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.4rem;
    min-block-size: var(--faserf-tap-min, 44px);
    padding-inline: 0.9rem;
    padding-block: 0.5rem;
    border-radius: var(--faserf-radius-full, 999px);
    border: 1px solid var(--faserf-border-strong);
    background: var(--faserf-surface-2, var(--faserf-surface));
    color: var(--faserf-text);
    font-size: 0.84rem;
    font-weight: 600;
    cursor: pointer;
    transition: background var(--faserf-duration-fast, 120ms) var(--faserf-ease-emphasized, ease),
      border-color var(--faserf-duration-fast, 120ms) var(--faserf-ease-emphasized, ease);
  }

  .fp-btn:hover:not(:disabled) {
    border-color: var(--faserf-accent);
  }

  .fp-btn-primary {
    background: var(--faserf-accent);
    border-color: var(--faserf-accent);
    color: var(--faserf-accent-contrast, var(--faserf-bg));
  }

  .fp-btn-danger {
    border-color: var(--faserf-err);
    color: var(--faserf-err);
    background: var(--faserf-err-soft);
  }

  .fp-btn-sm {
    min-block-size: var(--faserf-tap-min, 44px);
    padding-inline: 0.7rem;
    font-size: 0.78rem;
  }

  .fp-btn:disabled {
    opacity: 0.55;
    cursor: not-allowed;
  }

  .fp-btn:focus-visible,
  .fp-input:focus-visible,
  .fp-select:focus-visible {
    outline: 2px solid var(--faserf-focus-ring);
    outline-offset: 2px;
  }

  .fp-form-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    align-items: center;
  }

  .fp-input,
  .fp-select {
    min-block-size: var(--faserf-tap-min, 44px);
    padding-inline: 0.8rem;
    border-radius: var(--faserf-radius-md, 0.75rem);
    border: 1px solid var(--faserf-border-strong);
    background: var(--faserf-bg);
    color: var(--faserf-text);
    font-size: 0.86rem;
    min-inline-size: min(220px, 100%);
    flex: 1 1 200px;
  }

  .fp-kv-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 0.65rem;
  }

  .fp-kv-item {
    display: flex;
    flex-direction: column;
    gap: 0.2rem;
    padding: 0.65rem 0.75rem;
    border-radius: var(--faserf-radius-md, 0.75rem);
    background: var(--faserf-surface-2, var(--faserf-surface));
    border: 1px solid var(--faserf-border);
  }

  .fp-kv-label {
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: var(--faserf-text-muted);
  }

  .fp-kv-value {
    font-size: 0.92rem;
    font-weight: 600;
    color: var(--faserf-text);
    font-variant-numeric: tabular-nums;
    overflow-wrap: anywhere;
  }

  .fp-mobile-card {
    display: flex;
    flex-direction: column;
    gap: 0.45rem;
    padding: 0.8rem;
    border-radius: var(--faserf-radius-md, 0.75rem);
    background: var(--faserf-surface-2, var(--faserf-surface));
    border: 1px solid var(--faserf-border);
  }

  .fp-mobile-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    flex-wrap: wrap;
  }

  .fp-mono {
    font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    font-size: 0.8rem;
    overflow-wrap: anywhere;
  }

  .fp-chip-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem;
  }

  .fp-tag {
    display: inline-flex;
    align-items: center;
    padding-inline: 0.55rem;
    padding-block: 0.15rem;
    border-radius: var(--faserf-radius-full, 999px);
    background: var(--faserf-surface-2, var(--faserf-surface));
    border: 1px solid var(--faserf-border);
    font-size: 0.74rem;
    color: var(--faserf-text-muted);
    font-variant-numeric: tabular-nums;
  }

  .fp-progress-wrap {
    display: flex;
    flex-direction: column;
    gap: 0.3rem;
  }

  .fp-banner {
    padding: 0.65rem 0.9rem;
    border-radius: var(--faserf-radius-md, 0.75rem);
    border: 1px solid var(--faserf-border-strong);
    background: var(--faserf-surface-2, var(--faserf-surface));
    color: var(--faserf-text);
    font-size: 0.84rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem;
    flex-wrap: wrap;
  }

  .fp-banner-ok {
    border-color: var(--faserf-ok);
    background: var(--faserf-ok-soft);
  }

  .fp-banner-err {
    border-color: var(--faserf-err);
    background: var(--faserf-err-soft);
  }

  @media (prefers-reduced-motion: reduce) {
    .fp-btn {
      transition: none !important;
    }
  }

  :host-context(.faserf-low-perf) .fp-btn {
    transition: none !important;
  }
`;
