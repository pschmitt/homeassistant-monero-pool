"""Optional use of an SSH Host device (the ssh_host integration).

Nothing is imported from ssh_host, so this integration also works without it.
"""

from __future__ import annotations

from homeassistant.config_entries import ConfigEntryState
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError

from .api import SshRunner
from .exceptions import MoneroPoolConnectionError

SSH_HOST_DOMAIN = "ssh_host"


def make_ssh_host_runner(hass: HomeAssistant, entry_id: str) -> SshRunner:
    """Return a runner that executes commands on the given SSH Host entry."""

    async def run(command: str, timeout: float) -> tuple[int | None, str, str]:
        entry = hass.config_entries.async_get_entry(entry_id)
        if entry is None or entry.domain != SSH_HOST_DOMAIN:
            raise MoneroPoolConnectionError("The selected SSH host no longer exists")
        if entry.state is not ConfigEntryState.LOADED:
            raise MoneroPoolConnectionError(f"SSH host {entry.title} is not loaded")
        try:
            result = await entry.runtime_data.async_run(command, timeout=timeout)
        except HomeAssistantError as err:
            raise MoneroPoolConnectionError(f"SSH host {entry.title}: {err}") from err
        return result.exit_status, result.stdout, result.stderr

    return run
