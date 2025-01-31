"""Config flow for Airplay Monitor integration."""
from __future__ import annotations

import logging
import plistlib

import voluptuous as vol

from homeassistant.config_entries import ConfigFlow
from homeassistant.const import CONF_IP_ADDRESS
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .const import DOMAIN

_LOGGER = logging.getLogger(__name__)

AIRPLAY_CREATE_SCHEMA = vol.Schema({vol.Required(CONF_IP_ADDRESS): str})

class AirPlayMonitorConfigFlow(ConfigFlow, domain=DOMAIN):
    """Handle a config flow for AirPlay Monitor."""

    VERSION = 1

    async def async_step_user(self, user_input: dict[str, str] | None = None):
        """User initiated a flow via the user interface."""
        if user_input is not None:
            websession = async_get_clientsession(self.hass)
            resp = await websession.get("http://"+user_input[CONF_IP_ADDRESS]+":7000/info")
            pl = plistlib.loads(await resp.read())
            await self.async_set_unique_id(pl["deviceID"], raise_on_progress=False)
            self._abort_if_unique_id_configured()
            return self.async_create_entry(title=pl["name"], data=user_input )
        return self.async_show_form(
            step_id="user", data_schema=AIRPLAY_CREATE_SCHEMA
        )

