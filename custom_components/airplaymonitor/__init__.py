"""The Apple Airport Express Airplay Monitor integration."""

from __future__ import annotations

from datetime import timedelta

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant

PLATFORMS = [Platform.BINARY_SENSOR]

UPDATE_INTERVAL = timedelta(seconds=5)

async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up a config entry for AirPlay Monitor."""
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


