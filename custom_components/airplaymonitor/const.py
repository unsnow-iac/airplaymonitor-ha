"""Constants for the Apple Airport Express AirPlay Monitor integration."""

from datetime import timedelta

DOMAIN = "airplaymonitor"

# AirPlay /info endpoint (RAOP / AirTunes) exposed by the AirPort Express.
INFO_PORT = 7000

# How often to poll the device's /info endpoint.
UPDATE_INTERVAL = timedelta(seconds=5)

# Per-request timeout (seconds) for the /info HTTP GET.
REQUEST_TIMEOUT = 5

# statusFlags bit that is set while an AirPlay receiver session is active.
# Observed on an AirPort Express (model AirPort10,115): idle reads 0x004,
# active playback reads 0x804 — bit 0x800 is the session-active discriminator.
SESSION_ACTIVE_FLAG = 0x800
