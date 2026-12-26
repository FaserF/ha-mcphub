"""Diagnostics support for MCPHub."""

from __future__ import annotations

from typing import Any

from homeassistant.components.diagnostics import async_redact_data
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .const import CONF_API_KEY, CONF_API_URL, DATA_COORDINATOR, DOMAIN
from .coordinator import MCPHubCoordinator

TO_REDACT = {
    CONF_API_KEY,
    CONF_API_URL,
    "api_url",
    "url",
    "host",
    "github_token",
    "token",
    "access_token",
    "refresh_token",
    "password",
    "secret",
    "authorization",
    "cookie",
    "headers",
    "env",
}
ISSUE_KEYS_TO_REDACT = TO_REDACT | {"entry_title"}


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: ConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    coordinator: MCPHubCoordinator = hass.data[DOMAIN][entry.entry_id][DATA_COORDINATOR]

    return {
        "entry": async_redact_data(dict(entry.data), TO_REDACT),
        "options": async_redact_data(dict(entry.options), TO_REDACT),
        "coordinator_data": async_redact_data(
            dict(coordinator.data) if coordinator.data else {}, TO_REDACT
        ),
        "last_update_success": coordinator.last_update_success,
    }
