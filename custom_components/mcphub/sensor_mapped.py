"""Dynamically mapped sensor entities for custom MCP devices."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorStateClass,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from homeassistant.util import dt as dt_util

from .coordinator import MCPHubCoordinator
from .custom_mapping import (
    DeviceMapping,
    EntityMapping,
    extract_device_info,
    get_nested_value,
    render_template_str,
)


class MCPHubMappedSensor(CoordinatorEntity[MCPHubCoordinator], SensorEntity):
    """Dynamically mapped sensor for custom MCP devices."""

    _attr_has_entity_name = True

    def __init__(
        self,
        coordinator: MCPHubCoordinator,
        entry: ConfigEntry,
        mapping: DeviceMapping,
        entity_cfg: EntityMapping,
        device_data: dict[str, Any],
        collection_item: dict[str, Any] | None = None,
    ) -> None:
        """Initialize mapped sensor."""
        super().__init__(coordinator)
        self._entry = entry
        self._mapping = mapping
        self._entity_cfg = entity_cfg
        self._device_data = dict(device_data)
        self._collection_item = dict(collection_item) if collection_item else None

        ident_val = str(
            get_nested_value(device_data, mapping.device_identifier_key, mapping.id)
        )
        self._ident_val = ident_val
        clean_id = ident_val.replace(":", "_").replace(".", "_")

        if collection_item:
            item_id = str(
                collection_item.get(
                    entity_cfg.collection_id_key, collection_item.get("index", "")
                )
            )
            clean_item_id = item_id.replace(" ", "_").lower()
            self._attr_unique_id = (
                f"{entry.entry_id}_{clean_id}_{entity_cfg.key}_{clean_item_id}"
            )
            name_tpl = entity_cfg.name or "{item.name}"
            self._attr_name = render_template_str(name_tpl, {"item": collection_item})
        else:
            self._attr_unique_id = f"{entry.entry_id}_{clean_id}_{entity_cfg.key}"
            self._attr_name = entity_cfg.name or entity_cfg.key
        self._attr_native_value: Any = None

        cls_str = (entity_cfg.device_class or "").lower()
        if cls_str == "enum":
            self._attr_device_class = getattr(SensorDeviceClass, "ENUM", "enum")
            self._attr_options = entity_cfg.options
        elif cls_str == "timestamp":
            self._attr_device_class = getattr(
                SensorDeviceClass, "TIMESTAMP", "timestamp"
            )

        st_str = (entity_cfg.state_class or "").lower()
        if st_str == "measurement":
            self._attr_state_class = getattr(
                SensorStateClass, "MEASUREMENT", "measurement"
            )
        elif st_str == "total_increasing":
            self._attr_state_class = getattr(
                SensorStateClass, "TOTAL_INCREASING", "total_increasing"
            )

        if entity_cfg.unit_of_measurement:
            self._attr_native_unit_of_measurement = entity_cfg.unit_of_measurement

        self._update_state()

    @property
    def device_info(self) -> DeviceInfo:
        """Return dynamic device information extracted via custom mapping."""
        return extract_device_info(self._entry, self._mapping, self._device_data)

    def _update_state(self) -> None:
        """Update internal state and attributes safely."""
        status_val = get_nested_value(
            self._device_data, self._mapping.offline_policy.status_key
        )
        offline_vals = self._mapping.offline_policy.offline_values
        is_offline = status_val in offline_vals or (
            isinstance(status_val, str)
            and status_val.lower() in [str(x).lower() for x in offline_vals]
        )

        cls_str = (self._entity_cfg.device_class or "").lower()
        st_str = (self._entity_cfg.state_class or "").lower()

        if is_offline:
            if cls_str == "enum":
                self._attr_native_value = (
                    self._mapping.offline_policy.default_state_when_offline
                )
            elif cls_str == "timestamp":
                self._attr_native_value = None
            elif st_str in ("measurement", "total", "total_increasing"):
                self._attr_native_value = None
            self._attr_available = self._mapping.offline_policy.available_when_offline
            return

        self._attr_available = True
        source_data = (
            self._collection_item if self._collection_item else self._device_data
        )
        raw_val = get_nested_value(source_data, self._entity_cfg.value_path)
        val = (
            self._entity_cfg.state_map.get(raw_val, raw_val)
            if self._entity_cfg.state_map
            else raw_val
        )

        if cls_str == "timestamp":
            if val is None or val == "":
                self._attr_native_value = None
            elif isinstance(val, (int, float)):
                self._attr_native_value = dt_util.utc_from_timestamp(float(val))
            elif isinstance(val, str):
                parsed = dt_util.parse_datetime(val)
                self._attr_native_value = parsed if parsed is not None else None
            elif isinstance(val, datetime):
                self._attr_native_value = val
            else:
                self._attr_native_value = None
        elif st_str in ("measurement", "total", "total_increasing"):
            if val is None or val == "":
                self._attr_native_value = None
            else:
                try:
                    self._attr_native_value = (
                        int(val) if str(val).isdigit() else float(val)
                    )
                except (ValueError, TypeError):
                    self._attr_native_value = val
        else:
            self._attr_native_value = val

        if self._entity_cfg.attributes:
            attrs: dict[str, Any] = {}
            for ha_key, payload_path in self._entity_cfg.attributes.items():
                attrs[ha_key] = get_nested_value(source_data, payload_path)
            self._attr_extra_state_attributes = attrs

    def _handle_coordinator_update(self) -> None:
        """Handle updated coordinator data."""
        mapped_data = (self.coordinator.data or {}).get("mapped_data", {})
        payload = mapped_data.get(self._mapping.id)

        target_dev: dict[str, Any] | None = None
        if self._mapping.is_multi_device:
            devices = get_nested_value(payload, self._mapping.devices_path, []) or []
            for d in devices:
                ident = str(
                    get_nested_value(d, self._mapping.device_identifier_key, "")
                )
                if ident == self._ident_val:
                    target_dev = d
                    break
        elif isinstance(payload, dict):
            target_dev = payload

        if target_dev:
            self._device_data.update(target_dev)
            if self._collection_item:
                items = (
                    get_nested_value(target_dev, self._entity_cfg.collection_path, [])
                    or []
                )
                item_id = str(
                    self._collection_item.get(
                        self._entity_cfg.collection_id_key,
                        self._collection_item.get("index", ""),
                    )
                )
                for it in items:
                    if (
                        str(
                            it.get(
                                self._entity_cfg.collection_id_key,
                                it.get("index", ""),
                            )
                        )
                        == item_id
                    ):
                        self._collection_item.update(it)
                        break
            self._update_state()
            self.async_write_ha_state()
