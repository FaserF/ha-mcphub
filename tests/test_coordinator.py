# mypy: ignore-errors
"""Tests for MCPHub coordinator."""

from unittest.mock import AsyncMock, patch

import aiohttp
import pytest

from custom_components.mcphub.client import CannotConnect, InvalidAuth
from custom_components.mcphub.coordinator import (
    MCPHubCoordinator,
    UpdateFailedUnreachable,
)


@pytest.mark.asyncio
async def test_coordinator_update_success(hass, mock_client) -> None:
    """Test successful coordinator data update."""
    coordinator = MCPHubCoordinator(hass, mock_client)
    data = await coordinator._async_update_data()

    assert data["total_servers"] == 2
    assert data["connected_servers"] == 2
    assert data["total_tools"] == 2


@pytest.mark.asyncio
async def test_coordinator_update_failure(hass, mock_client) -> None:
    """Test coordinator update failure handling after retries."""
    mock_client.async_get_status_overview = AsyncMock(
        side_effect=CannotConnect("Conn err")
    )
    coordinator = MCPHubCoordinator(hass, mock_client)

    with (
        patch("custom_components.mcphub.coordinator.asyncio.sleep", new=AsyncMock()),
        pytest.raises(UpdateFailedUnreachable),
    ):
        await coordinator._async_update_data()
    assert mock_client.async_get_status_overview.await_count == 3


@pytest.mark.asyncio
async def test_coordinator_auth_failure(hass, mock_client) -> None:
    """Test coordinator raises ConfigEntryAuthFailed on InvalidAuth without retrying."""
    from homeassistant.exceptions import ConfigEntryAuthFailed

    mock_client.async_get_status_overview = AsyncMock(
        side_effect=InvalidAuth("bad token")
    )
    coordinator = MCPHubCoordinator(hass, mock_client)

    with pytest.raises(ConfigEntryAuthFailed):
        await coordinator._async_update_data()
    assert mock_client.async_get_status_overview.await_count == 1


@pytest.mark.asyncio
async def test_coordinator_retries_transient_disconnect(hass, mock_client) -> None:
    """Test coordinator retries transient ServerDisconnectedError before succeeding."""
    overview = await mock_client.async_get_status_overview()
    mock_client.async_get_status_overview = AsyncMock(
        side_effect=[aiohttp.ServerDisconnectedError(), overview]
    )
    coordinator = MCPHubCoordinator(hass, mock_client)

    with patch(
        "custom_components.mcphub.coordinator.asyncio.sleep", new=AsyncMock()
    ) as mock_sleep:
        data = await coordinator._async_update_data()

    assert data["total_servers"] == 2
    assert mock_client.async_get_status_overview.await_count == 2
    mock_sleep.assert_awaited_once()
