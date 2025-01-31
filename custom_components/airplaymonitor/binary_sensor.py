"""AirPlay Monitor binary sensor entities."""

import plistlib

from aiohttp import ClientConnectorError

from homeassistant.components.binary_sensor import (
    BinarySensorDeviceClass,
    BinarySensorEntity,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_IP_ADDRESS
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.entity_platform import AddEntitiesCallback


async def async_setup_entry(
    hass: HomeAssistant,
    config_entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Load AirPlay Monitor."""
    pl = await get_pl_data(hass, config_entry.data[CONF_IP_ADDRESS])
    if pl is None:
        pl = {}
        pl["name"] = config_entry.title
        pl["deviceID"] = config_entry.unique_id
    async_add_entities([AppleAirPortExpressAirPlayConnected(hass, pl['name'], config_entry.data[CONF_IP_ADDRESS], pl['deviceID'])],update_before_add=True)

class AppleAirPortExpressAirPlayConnected(BinarySensorEntity):
    """Apple Airport Express AirPlay Connected binary sensor."""

    def __init__(self, hass : HomeAssistant, name: str, host: str, unique_id: str) -> None:
        """Initialize the Apple TV media player."""
        self._hass = hass
        self._attr_has_entity_name = True
        self._attr_name =  name + " AirPlay Connected"
        self._host = host
        self._attr_unique_id = unique_id
        self._attr_device_class = BinarySensorDeviceClass.CONNECTIVITY

    async def async_update(self):
        """Retrieve latest state."""
        pl = await get_pl_data(self._hass, self._host)
        if pl is not None:
            self._attr_is_on = pl["statusFlags"]!=4

async def get_pl_data(hass : HomeAssistant,host):
    """Get the latest data from the Apple Airport Express."""
    websession = async_get_clientsession(hass)
    try:
        resp = await websession.get("http://"+host+":7000/info")
        return plistlib.loads(await resp.read())
    except ClientConnectorError:
        return None
