"""Predefined default custom mappings for IPP Printer (Android ADB removed; use ha-smarthome-launcher)."""

from __future__ import annotations

from typing import Any

from .models import DeviceMapping

DEFAULT_PRINTER_MAPPING_DICT: dict[str, Any] = {
    "id": "printer_ipp",
    "name": "HP LaserJet MFP M426fdw IPP",
    "server_name": "printer",
    "discovery_tool": "printer_status",
    "discovery_params": {},
    "is_multi_device": False,
    "device_identifier_key": "uuid",
    "device_info": {
        "name_path": "name",
        "manufacturer_path": "manufacturer",
        "model_path": "model",
        "sw_version_path": "sw_version",
        "serial_path": "serial",
        "mac_path": "mac",
        "configuration_url_path": "more_info",
    },
    "offline_policy": {
        "status_key": "online",
        "offline_values": [False, "false", "offline", "unreachable"],
        "available_when_offline": True,
        "default_state_when_offline": "offline",
    },
    "entities": [
        {
            "platform": "sensor",
            "key": "printer_status",
            "name": None,
            "device_class": "enum",
            "options": ["idle", "printing", "stopped", "offline"],
            "value_path": "state",
            "attributes": {
                "printer_info": "info",
                "serial": "serial",
                "location": "location",
                "message": "state_message",
                "reasons": "state_reasons",
                "pages_completed": "counters.pages_completed",
                "media_sheets_completed": "counters.media_sheets_completed",
                "more_info": "more_info",
            },
        },
        {
            "platform": "sensor",
            "key": "uptime",
            "name": "Betriebszeit",
            "device_class": "timestamp",
            "value_path": "booted_at",
        },
        {
            "platform": "sensor",
            "key": "marker",
            "is_collection": True,
            "collection_path": "markers",
            "collection_id_key": "name",
            "name": "{item.name}",
            "unit_of_measurement": "%",
            "state_class": "measurement",
            "value_path": "level",
            "attributes": {
                "marker_type": "marker_type",
                "high_level": "high_level",
                "low_level": "low_level",
                "color": "color",
            },
        },
        {
            "platform": "sensor",
            "key": "pages_completed",
            "name": "Gedruckte Seiten",
            "state_class": "total_increasing",
            "value_path": "counters.pages_completed",
        },
        {
            "platform": "switch",
            "key": "power",
            "name": "Drucker Strom",
            "value_path": "power",
            "actions": {
                "turn_on": {
                    "tool": "printer_power_on",
                    "args_template": {"wait_for_online": False},
                },
                "turn_off": {
                    "tool": "printer_power_off",
                    "args_template": {},
                },
            },
        },
        {
            "platform": "button",
            "key": "power_on_wait",
            "name": "Drucker Einschalten & Warten",
            "actions": {
                "press": {
                    "tool": "printer_power_on",
                    "args_template": {"wait_for_online": True},
                },
            },
        },
        {
            "platform": "binary_sensor",
            "key": "media_empty",
            "name": "Papier leer",
            "device_class": "problem",
            "value_path": "flags.media_empty",
        },
        {
            "platform": "binary_sensor",
            "key": "media_jam",
            "name": "Papierstau",
            "device_class": "problem",
            "value_path": "flags.media_jam",
        },
        {
            "platform": "binary_sensor",
            "key": "cover_open",
            "name": "Klappe offen",
            "device_class": "door",
            "value_path": "flags.cover_open",
        },
        {
            "platform": "binary_sensor",
            "key": "adf_loaded",
            "name": "Dokumenteneinzug (ADF) geladen",
            "device_class": "occupancy",
            "value_path": "flags.adf_loaded",
        },
        {
            "platform": "button",
            "key": "scan_to_paperless",
            "name": "Dokument Scannen & an Paperless senden",
            "actions": {
                "press": {
                    "tool": "printer_scan",
                    "args_template": {
                        "source": "Platen",
                        "color_mode": "RGB24",
                        "resolution": 300,
                        "upload_to_paperless": True,
                    },
                },
            },
        },
        {
            "platform": "button",
            "key": "scan_adf_to_paperless",
            "name": "Einzug (ADF) Scannen & an Paperless senden",
            "actions": {
                "press": {
                    "tool": "printer_scan",
                    "args_template": {
                        "source": "Feeder",
                        "color_mode": "RGB24",
                        "resolution": 300,
                        "duplex": True,
                        "upload_to_paperless": True,
                    },
                },
            },
        },
    ],
}

DEFAULT_MAPPINGS: list[dict[str, Any]] = [
    DEFAULT_PRINTER_MAPPING_DICT,
]


def get_default_device_mappings() -> list[DeviceMapping]:
    """Return parsed default DeviceMapping list."""
    return [DeviceMapping.from_dict(d) for d in DEFAULT_MAPPINGS]
