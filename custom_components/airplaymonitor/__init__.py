"""The Apple Airport Express Airplay Monitor integration."""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_IP_ADDRESS, Platform
from homeassistant.core import HomeAssistant

from .coordinator import AirPlayMonitorCoordinator

PLATFORMS = [Platform.BINARY_SENSOR]

type AirPlayMonitorConfigEntry = ConfigEntry[AirPlayMonitorCoordinator]


async def async_setup_entry(
    hass: HomeAssistant, entry: AirPlayMonitorConfigEntry
) -> bool:
    """Set up a config entry for AirPlay Monitor."""
    coordinator = AirPlayMonitorCoordinator(hass, entry.data[CONF_IP_ADDRESS])

    # Soft first refresh on purpose: do NOT use async_config_entry_first_refresh().
    # If the AirPort is unreachable at startup that would raise ConfigEntryNotReady
    # and the entity would not be created — which is exactly the moment a
    # service-down watchdog needs an `unavailable` entity to power-cycle the
    # device. async_refresh() lets setup succeed and the entity reflect
    # availability instead.
    await coordinator.async_refresh()
    entry.runtime_data = coordinator

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(
    hass: HomeAssistant, entry: AirPlayMonitorConfigEntry
) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
