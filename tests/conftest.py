# mypy: ignore-errors
"""Pytest configuration and fixtures for the MCPHub integration tests."""

import sys
import types
from pathlib import Path
from typing import Any
from unittest.mock import AsyncMock, MagicMock

import pytest

TESTS_DIR = str(Path(__file__).resolve().parent)
if TESTS_DIR not in sys.path:
    sys.path.insert(0, TESTS_DIR)

from ha_mock_components import register_component_mocks  # noqa: E402
from ha_mock_helpers import (  # noqa: E402
    MockCoordinatorEntity,
    MockDataUpdateCoordinator,
    MockEntity,
    MockEntityDescription,
    mock_submodule,
)

# Setup homeassistant mock structure
mock_submodule("homeassistant.const")
mock_submodule("homeassistant.core")
mock_submodule("homeassistant.exceptions")
mock_submodule("homeassistant.data_entry_flow")
mock_submodule("homeassistant.config_entries")
mock_submodule("homeassistant.helpers.update_coordinator")
mock_submodule("homeassistant.helpers.entity")
mock_submodule("homeassistant.helpers.entity_platform")
mock_submodule("homeassistant.helpers.aiohttp_client")
mock_submodule("homeassistant.helpers.config_validation")
mock_submodule("homeassistant.helpers.template")
mock_submodule("homeassistant.helpers.selector")
mock_submodule("homeassistant.helpers.llm")
mock_submodule("homeassistant.components.sensor")
mock_submodule("homeassistant.components.binary_sensor")
mock_submodule("homeassistant.components.button")
mock_submodule("homeassistant.components.select")
mock_submodule("homeassistant.components.switch")
mock_submodule("homeassistant.components.image")
mock_submodule("homeassistant.components.camera")
mock_submodule("homeassistant.components.diagnostics")
mock_submodule("homeassistant.components.conversation")
mock_submodule("homeassistant.components.text")
mock_submodule("homeassistant.components.number")
mock_submodule("homeassistant.components.update")
mock_submodule("homeassistant.components.media_player")
mock_submodule("homeassistant.components.remote")
mock_submodule("homeassistant.util.dt")
mock_submodule("homeassistant.helpers.device_registry")
mock_submodule("homeassistant.helpers.entity_registry")

# Assign standard attributes
ha_const = sys.modules["homeassistant.const"]
ha_const.Platform = types.SimpleNamespace(
    CONVERSATION="conversation",
    SENSOR="sensor",
    TTS="tts",
    STT="stt",
    BINARY_SENSOR="binary_sensor",
    BUTTON="button",
    SELECT="select",
    SWITCH="switch",
    IMAGE="image",
    NOTIFY="notify",
    TEXT="text",
    NUMBER="number",
    UPDATE="update",
    MEDIA_PLAYER="media_player",
    REMOTE="remote",
)
ha_const.CONF_NAME = "name"
ha_const.EntityCategory = types.SimpleNamespace(
    DIAGNOSTIC="diagnostic",
    CONFIG="config",
)

ha_core = sys.modules["homeassistant.core"]
ha_core.HomeAssistant = MagicMock
ha_core.ServiceCall = MagicMock
ha_core.SupportsResponse = types.SimpleNamespace(
    NONE="none",
    OPTIONAL="optional",
    ONLY="only",
)
ha_core.callback = lambda fn: fn

ha_exc = sys.modules["homeassistant.exceptions"]


class MockHomeAssistantError(Exception):
    pass


ha_exc.HomeAssistantError = MockHomeAssistantError


class MockUpdateFailed(MockHomeAssistantError):
    pass


coord_module = sys.modules["homeassistant.helpers.update_coordinator"]
coord_module.DataUpdateCoordinator = MockDataUpdateCoordinator
coord_module.CoordinatorEntity = MockCoordinatorEntity
coord_module.UpdateFailed = MockUpdateFailed
coord_module.UpdateFailedUnreachable = MockUpdateFailed

entity_module = sys.modules["homeassistant.helpers.entity"]
entity_module.Entity = MockEntity

sensor_module = sys.modules["homeassistant.components.sensor"]


class MockSensorEntity(MockEntity):
    _attr_native_value: Any = None
    _attr_native_unit_of_measurement: str | None = None
    _attr_state_class: Any = None
    _attr_device_class: Any = None

    @property
    def native_value(self) -> Any:
        return self._attr_native_value


sensor_module.SensorEntity = MockSensorEntity
sensor_module.SensorEntityDescription = MockEntityDescription
sensor_module.SensorStateClass = types.SimpleNamespace(
    MEASUREMENT="measurement",
    TOTAL="total",
    TOTAL_INCREASING="total_increasing",
)
sensor_module.SensorDeviceClass = types.SimpleNamespace(
    DURATION="duration",
    DATA_SIZE="data_size",
)

# Binary Sensor module
bs_module = sys.modules["homeassistant.components.binary_sensor"]


class MockBinarySensorEntity(MockEntity):
    _attr_is_on: bool = False

    @property
    def is_on(self) -> bool:
        return self._attr_is_on


bs_module.BinarySensorEntity = MockBinarySensorEntity
bs_module.BinarySensorEntityDescription = MockEntityDescription
bs_module.BinarySensorDeviceClass = types.SimpleNamespace(
    CONNECTIVITY="connectivity",
    PROBLEM="problem",
    RUNNING="running",
)

# Button module
btn_module = sys.modules["homeassistant.components.button"]


class MockButtonEntity(MockEntity):
    async def async_press(self) -> None:
        pass


btn_module.ButtonEntity = MockButtonEntity
btn_module.ButtonEntityDescription = MockEntityDescription
btn_module.ButtonDeviceClass = types.SimpleNamespace(
    RESTART="restart",
    UPDATE="update",
)

# Select module
select_module = sys.modules["homeassistant.components.select"]


class MockSelectEntity(MockEntity):
    _attr_current_option: str | None = None
    _attr_options: list[str] = []

    @property
    def current_option(self) -> str | None:
        return self._attr_current_option

    @property
    def options(self) -> list[str]:
        return self._attr_options

    async def async_select_option(self, option: str) -> None:
        self._attr_current_option = option


select_module.SelectEntity = MockSelectEntity
select_module.SelectEntityDescription = MockEntityDescription

# Switch module
switch_module = sys.modules["homeassistant.components.switch"]


class MockSwitchEntity(MockEntity):
    _attr_is_on: bool = False

    @property
    def is_on(self) -> bool:
        return self._attr_is_on

    async def async_turn_on(self, **kwargs: Any) -> None:
        self._attr_is_on = True

    async def async_turn_off(self, **kwargs: Any) -> None:
        self._attr_is_on = False


switch_module.SwitchEntity = MockSwitchEntity
switch_module.SwitchEntityDescription = MockEntityDescription

# Notify module
mock_submodule("homeassistant.components.notify")
notify_module = sys.modules["homeassistant.components.notify"]


class MockNotifyEntity(MockEntity):
    async def async_send_message(
        self,
        message: str,
        title: str | None = None,
        data: dict[str, Any] | None = None,
    ) -> None:
        pass


notify_module.NotifyEntity = MockNotifyEntity

# Image module
image_module = sys.modules["homeassistant.components.image"]


class MockImageEntity(MockEntity):
    def __init__(self, hass: Any) -> None:
        self.hass = hass


image_module.ImageEntity = MockImageEntity

# Text module
text_module = sys.modules["homeassistant.components.text"]


class MockTextEntity(MockEntity):
    _attr_native_value: str = ""

    @property
    def native_value(self) -> str:
        return self._attr_native_value

    async def async_set_value(self, value: str) -> None:
        self._attr_native_value = value


text_module.TextEntity = MockTextEntity
text_module.TextEntityDescription = MockEntityDescription

# Number module
num_module = sys.modules["homeassistant.components.number"]


class MockNumberEntity(MockEntity):
    _attr_native_value: float = 0.0

    @property
    def native_value(self) -> float:
        return self._attr_native_value

    async def async_set_native_value(self, value: float) -> None:
        self._attr_native_value = value


num_module.NumberEntity = MockNumberEntity
num_module.NumberEntityDescription = MockEntityDescription

# Update module
upd_module = sys.modules["homeassistant.components.update"]


class MockUpdateEntity(MockEntity):
    _attr_installed_version: str | None = None
    _attr_latest_version: str | None = None

    @property
    def installed_version(self) -> str | None:
        return self._attr_installed_version

    @property
    def latest_version(self) -> str | None:
        return self._attr_latest_version

    async def async_install(
        self, version: str | None, backup: bool, **kwargs: Any
    ) -> None:
        pass


upd_module.UpdateEntity = MockUpdateEntity
upd_module.UpdateEntityDescription = MockEntityDescription
upd_module.UpdateDeviceClass = types.SimpleNamespace(FIRMWARE="firmware")
upd_module.UpdateEntityFeature = types.SimpleNamespace(
    INSTALL=1, BACKUP=2, PROGRESS=4, SPECIFIC_VERSION=8, RELEASE_NOTES=16
)

# Media Player module
mp_module = sys.modules["homeassistant.components.media_player"]


class MockMediaPlayerEntity(MockEntity):
    _attr_state: Any = None
    _attr_volume_level: float | None = None
    _attr_is_volume_muted: bool | None = False
    _attr_source: str | None = None
    _attr_source_list: list[str] | None = None
    _attr_supported_features: int = 0
    _attr_app_id: str | None = None
    _attr_app_name: str | None = None
    _attr_available: bool = True

    @property
    def state(self) -> Any:
        return self._attr_state

    @property
    def volume_level(self) -> float | None:
        return self._attr_volume_level

    @property
    def is_volume_muted(self) -> bool | None:
        return self._attr_is_volume_muted

    @property
    def source(self) -> str | None:
        return self._attr_source

    @property
    def source_list(self) -> list[str] | None:
        return self._attr_source_list

    @property
    def device_class(self) -> Any:
        return getattr(self, "_attr_device_class", None)

    @property
    def supported_features(self) -> int:
        return self._attr_supported_features

    @property
    def available(self) -> bool:
        return self._attr_available

    def async_write_ha_state(self) -> None:
        pass


mp_module.MediaPlayerEntity = MockMediaPlayerEntity
mp_module.MediaPlayerEntityFeature = types.SimpleNamespace(
    PAUSE=1,
    PLAY=2,
    STOP=4,
    NEXT_TRACK=8,
    PREVIOUS_TRACK=16,
    VOLUME_SET=32,
    VOLUME_STEP=64,
    VOLUME_MUTE=128,
    TURN_ON=256,
    TURN_OFF=512,
    SELECT_SOURCE=1024,
)
mp_module.MediaPlayerState = types.SimpleNamespace(
    OFF="off",
    ON="on",
    PLAYING="playing",
    PAUSED="paused",
    IDLE="idle",
    STANDBY="standby",
)
mp_module.MediaPlayerDeviceClass = types.SimpleNamespace(
    TV="tv",
    RECEIVER="receiver",
)


register_component_mocks()

@pytest.fixture
def hass() -> MagicMock:
    """Mock Home Assistant core fixture."""
    mock = MagicMock()
    mock.data = {}
    mock.services = MagicMock()
    mock.services.has_service = MagicMock(return_value=False)
    mock.services.async_register = MagicMock()
    mock.services.async_call = AsyncMock()
    mock.config_entries = MagicMock()
    mock.config_entries.async_entries = MagicMock(return_value=[])
    mock.config_entries.async_forward_entry_setups = AsyncMock(return_value=True)
    mock.config_entries.async_unload_platforms = AsyncMock(return_value=True)
    mock.config_entries.async_reload = AsyncMock(return_value=True)

    def mock_update_entry(
        entry: Any, *, options: Any = None, data: Any = None, **kwargs: Any
    ) -> bool:
        if options is not None:
            entry.options = dict(options)
        if data is not None:
            entry.data = dict(data)
        return True

    mock.config_entries.async_update_entry = MagicMock(side_effect=mock_update_entry)
    return mock


@pytest.fixture
def mock_client() -> MagicMock:
    """Mock MCPHubClient."""
    client = MagicMock()
    sample_servers = [
        {
            "name": "finance",
            "version": "1.2.0",
            "status": "connected",
            "enabled": True,
            "tools": [
                {"name": "finance-finance_get_quote", "description": "Get quote"}
            ],
            "config": {
                "type": "stdio",
                "description": "Yahoo Finance MCP Server",
            },
        },
        {
            "name": "openwrt",
            "version": "1.2.0",
            "status": "connected",
            "enabled": True,
            "tools": [{"name": "openwrt-get_status", "description": "Status"}],
            "config": {
                "type": "stdio",
                "description": "OpenWrt Router MCP Server",
            },
        },
    ]
    client.async_get_servers = AsyncMock(return_value=sample_servers)
    client.async_get_status_overview = AsyncMock(
        return_value={
            "latency_ms": 12.5,
            "total_servers": 2,
            "connected_servers": 2,
            "total_tools": 2,
            "servers": sample_servers,
        }
    )
    client.async_toggle_server = AsyncMock(return_value=True)
    client.async_reload_server = AsyncMock(return_value=True)
    client.async_clear_cache = AsyncMock(return_value=True)
    client.async_call_tool = AsyncMock(
        return_value={"content": [{"type": "text", "text": '{"price": 150}'}]}
    )
    client.async_list_tools = AsyncMock(
        return_value=[{"name": "finance-finance_get_quote", "description": "Get quote"}]
    )
    client.close = AsyncMock()
    return client


@pytest.fixture
def mock_config_entry() -> MagicMock:
    """Mock ConfigEntry."""
    entry = MagicMock()
    entry.entry_id = "test_mcphub_entry"
    entry.version = 1
    entry.title = "MCPHub Gateway"
    entry.data = {
        "api_url": "http://localhost:3000",
        "api_key": "test_mcphub_token",
        "default_group": "$smart",
    }
    entry.options = {
        "poll_interval": 30,
        "default_group": "$smart",
    }
    entry.async_on_unload = MagicMock()
    entry.add_update_listener = MagicMock()
    return entry
