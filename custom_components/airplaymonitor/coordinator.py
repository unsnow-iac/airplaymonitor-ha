"""DataUpdateCoordinator for the Apple Airport Express AirPlay Monitor."""

from __future__ import annotations

import asyncio
import logging
import plistlib
from typing import Any
from xml.parsers.expat import ExpatError

import aiohttp

from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .const import DOMAIN, INFO_PORT, REQUEST_TIMEOUT, UPDATE_INTERVAL

_LOGGER = logging.getLogger(__name__)

# Errors that mean "could not read /info this cycle" — connectivity, timeout,
# or an unparseable plist body. Mapped onto availability by the coordinator and
# onto a "cannot_connect" form error by the config flow.
INFO_FETCH_ERRORS = (
    aiohttp.ClientError,
    TimeoutError,
    OSError,
    plistlib.InvalidFileException,
    ExpatError,
)


async def async_fetch_info(hass: HomeAssistant, host: str) -> dict[str, Any]:
    """Fetch and parse the AirPort Express /info plist.

    Raises on any connectivity / timeout / parse failure so callers can map the
    error onto availability (coordinator) or a config-flow error.
    """
    session = async_get_clientsession(hass)
    async with asyncio.timeout(REQUEST_TIMEOUT):
        resp = await session.get(f"http://{host}:{INFO_PORT}/info")
        raw = await resp.read()
    return plistlib.loads(raw)


class AirPlayMonitorCoordinator(DataUpdateCoordinator[dict[str, Any]]):
    """Polls an AirPort Express /info endpoint for its AirPlay session state."""

    def __init__(self, hass: HomeAssistant, host: str) -> None:
        """Initialize the coordinator."""
        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=UPDATE_INTERVAL,
        )
        self.host = host

    async def _async_update_data(self) -> dict[str, Any]:
        """Fetch the latest /info payload, mapping failures to unavailability."""
        try:
            return await async_fetch_info(self.hass, self.host)
        except INFO_FETCH_ERRORS as err:
            raise UpdateFailed(f"Error communicating with {self.host}: {err}") from err
