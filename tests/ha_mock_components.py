# mypy: ignore-errors
"""Component-level Home Assistant mocks (remote, dt, diagnostics, registry, conversation, template)."""

import datetime
import sys
import types
from dataclasses import dataclass
from typing import Any
from unittest.mock import MagicMock

from ha_mock_helpers import MockConfigFlow, MockEntity, MockOptionsFlow


def register_component_mocks() -> None:
    """Register remote, dt, diagnostics, registries, conversation, config, and template mocks."""
    # Remote module
    remote_module = sys.modules["homeassistant.components.remote"]


    class MockRemoteEntity(MockEntity):
        _attr_is_on: bool = False
        _attr_available: bool = True

        @property
        def is_on(self) -> bool:
            return self._attr_is_on

        @property
        def available(self) -> bool:
            return self._attr_available

        def async_write_ha_state(self) -> None:
            pass


    remote_module.RemoteEntity = MockRemoteEntity
    remote_module.RemoteEntityFeature = types.SimpleNamespace(
        LEARN_COMMAND=1,
        DELETE_COMMAND=2,
    )

    # dt_util
    dt_module = sys.modules["homeassistant.util.dt"]

    dt_module.utcnow = lambda: datetime.datetime.now(datetime.UTC)


    def mock_parse_datetime(dt_str: str) -> datetime.datetime | None:
        try:
            return datetime.datetime.fromisoformat(dt_str.replace("Z", "+00:00"))
        except Exception:
            return None


    dt_module.parse_datetime = mock_parse_datetime
    dt_module.utc_from_timestamp = lambda ts: datetime.datetime.fromtimestamp(
        float(ts), datetime.UTC
    )


    # Diagnostics module
    diag_module = sys.modules["homeassistant.components.diagnostics"]


    def mock_async_redact_data(data: dict[str, Any], to_redact: Any) -> dict[str, Any]:
        redacted = dict(data)
        for k in data:
            if k in to_redact:
                redacted[k] = "**REDACTED**"
        return redacted


    diag_module.async_redact_data = mock_async_redact_data

    # Device Registry and Entity Registry
    dr_module = sys.modules["homeassistant.helpers.device_registry"]


    class MockDeviceInfo(dict):
        def __init__(self, **kwargs: Any) -> None:
            super().__init__(**kwargs)
            for k, v in kwargs.items():
                setattr(self, k, v)


    dr_module.DeviceInfo = MockDeviceInfo
    mock_dev_reg = MagicMock()
    mock_dev_reg.devices = {}
    mock_dev_entry = MagicMock()
    mock_dev_entry.id = "dev_123"
    mock_dev_entry.name = "MCPHub Gateway"
    mock_dev_entry.identifiers = {("mcphub", "test_mcphub_entry")}
    mock_dev_entry.manufacturer = "MCPHub"
    mock_dev_entry.model = "AI Gateway & Router"
    mock_dev_entry.sw_version = "0.1.0"
    mock_dev_entry.configuration_url = "http://mcphub:20128/v1"
    dr_module.async_get = MagicMock(return_value=mock_dev_reg)
    dr_module.async_entries_for_config_entry = MagicMock(return_value=[mock_dev_entry])

    er_module = sys.modules["homeassistant.helpers.entity_registry"]
    mock_ent_reg = MagicMock()
    mock_ent_entry = MagicMock()
    mock_ent_entry.entity_id = "sensor.mcphub_gateway_response_time"
    mock_ent_entry.domain = "sensor"
    mock_ent_entry.platform = "mcphub"
    mock_ent_entry.unique_id = "test_mcphub_entry_latency_ms"
    mock_ent_entry.disabled = False
    mock_ent_entry.disabled_by = None
    mock_ent_entry.entity_category = None
    er_module.async_get = MagicMock(return_value=mock_ent_reg)
    er_module.async_entries_for_config_entry = MagicMock(return_value=[mock_ent_entry])

    # Conversation module
    conv_module = sys.modules["homeassistant.components.conversation"]


    class MockConversationEntity(MockEntity):
        _attr_supported_features = 1


    conv_module.ConversationEntity = MockConversationEntity
    conv_module.ConversationEntityFeature = types.SimpleNamespace(CONTROL=1)


    @dataclass
    class MockConversationInput:
        text: str
        context: Any = None
        conversation_id: str | None = None
        device_id: str | None = None
        language: str = "en"
        agent_id: str | None = None


    conv_module.ConversationInput = MockConversationInput


    @dataclass
    class MockConversationResult:
        response: Any
        conversation_id: str | None = None


    conv_module.ConversationResult = MockConversationResult


    class MockIntentResponse:
        def __init__(self, language: str = "en") -> None:
            self.language = language
            self.speech: str | None = None

        def async_set_speech(self, speech: str) -> None:
            self.speech = speech


    conv_module.intent = types.SimpleNamespace(IntentResponse=MockIntentResponse)

    cfg_module = sys.modules["homeassistant.config_entries"]
    cfg_module.ConfigFlow = MockConfigFlow
    cfg_module.OptionsFlow = MockOptionsFlow
    cfg_module.ConfigEntry = MagicMock

    tpl_module = sys.modules["homeassistant.helpers.template"]


    class MockTemplate:
        def __init__(self, template_str: str, hass: Any = None) -> None:
            self.template_str = template_str
            self.hass = hass

        def async_render(self, parse_result: bool = False) -> str:
            return self.template_str


    tpl_module.Template = MockTemplate
