"""AirPlay Monitor binary sensor entities."""

from __future__ import annotations

from homeassistant.components.binary_sensor import (
    BinarySensorDeviceClass,
    BinarySensorEntity,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from . import AirPlayMonitorConfigEntry
from .const import SESSION_ACTIVE_FLAG
from .coordinator import AirPlayMonitorCoordinator


async def async_setup_entry(
    hass: HomeAssistant,
    entry: AirPlayMonitorConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the AirPlay Monitor binary sensor."""
    coordinator = entry.runtime_data
    data = coordinator.data or {}
    name = data.get("name") or entry.title
    async_add_entities(
        [AppleAirPortExpressAirPlayConnected(coordinator, name, entry.unique_id)]
    )


class AppleAirPortExpressAirPlayConnected(
    CoordinatorEntity[AirPlayMonitorCoordinator], BinarySensorEntity
):
    """Reports whether an AirPlay receiver session is active on the AirPort Express."""

    _attr_has_entity_name = True
    _attr_device_class = BinarySensorDeviceClass.CONNECTIVITY

    def __init__(
        self,
        coordinator: AirPlayMonitorCoordinator,
        name: str,
        unique_id: str,
    ) -> None:
        """Initialize the binary sensor."""
        super().__init__(coordinator)
        # Preserve the original name/unique_id composition so the existing
        # entity_id and registry entry are kept across the upgrade.
        self._attr_name = name + " AirPlay Connected"
        self._attr_unique_id = unique_id

    @property
    def is_on(self) -> bool:
        """Return True when an AirPlay receiver session is active."""
        data = self.coordinator.data or {}
        return bool(data.get("statusFlags", 0) & SESSION_ACTIVE_FLAG)
