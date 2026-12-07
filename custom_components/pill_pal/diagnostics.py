"""Diagnostics. People attach these to public issues, so anything that names the
household, its network or its reminders is redacted, along with the grant key."""
from __future__ import annotations

from typing import Any

from homeassistant.components.diagnostics import async_redact_data
from homeassistant.const import CONF_HOST
from homeassistant.core import HomeAssistant

from . import PillPalConfigEntry
from .const import CONF_GRANT_KEY

# async_redact_data matches these keys at any depth: the Wi-Fi name and lamp IP under
# `network`, the controller names on statuses, the text on statuses, and reminder,
# schedule and occurrence names.
REDACT = {CONF_GRANT_KEY, CONF_HOST, "ssid", "ip", "ownerLabel", "label", "name"}


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: PillPalConfigEntry
) -> dict[str, Any]:
    runtime = entry.runtime_data
    return {
        "entry": async_redact_data(dict(entry.data), REDACT),
        "stream_connected": runtime.stream.connected,
        "state": async_redact_data(runtime.coordinator.data, REDACT),
    }
