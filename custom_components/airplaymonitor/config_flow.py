"""Config flow for Airplay Monitor integration."""

from __future__ import annotations

import logging
from typing import Any

import voluptuous as vol

from homeassistant.config_entries import ConfigFlow, ConfigFlowResult
from homeassistant.const import CONF_IP_ADDRESS

from .const import DOMAIN
from .coordinator import INFO_FETCH_ERRORS, async_fetch_info

_LOGGER = logging.getLogger(__name__)

AIRPLAY_CREATE_SCHEMA = vol.Schema({vol.Required(CONF_IP_ADDRESS): str})


class AirPlayMonitorConfigFlow(ConfigFlow, domain=DOMAIN):
    """Handle a config flow for AirPlay Monitor."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """User initiated a flow via the user interface."""
        errors: dict[str, str] = {}
        if user_input is not None:
            host = user_input[CONF_IP_ADDRESS]
            try:
                info = await async_fetch_info(self.hass, host)
            except INFO_FETCH_ERRORS:
                _LOGGER.debug("Cannot connect to %s", host, exc_info=True)
                errors["base"] = "cannot_connect"
            else:
                await self.async_set_unique_id(
                    info["deviceID"], raise_on_progress=False
                )
                self._abort_if_unique_id_configured()
                return self.async_create_entry(title=info["name"], data=user_input)
        return self.async_show_form(
            step_id="user", data_schema=AIRPLAY_CREATE_SCHEMA, errors=errors
        )
