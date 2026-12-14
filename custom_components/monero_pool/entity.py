"""Base entities for Monero pool stats."""

from __future__ import annotations

from typing import Any

from homeassistant.helpers import device_registry as dr
from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from homeassistant.util import slugify

from .const import CONF_SSH_HOST_ENTRY, DOMAIN
from .coordinator import MoneroPoolCoordinator


def suggest_entity_id(domain: str, coordinator: MoneroPoolCoordinator, suffix: str) -> str:
    """Suggest an entity ID based on the config entry title."""
    return f"{domain}.{slugify(f'{coordinator.config_entry.title} {suffix}')}"


class MoneroPoolEntity(CoordinatorEntity[MoneroPoolCoordinator]):
    """Base entity for Monero pool sensors."""

    _attr_has_entity_name = True

    @property
    def device_info(self) -> DeviceInfo:
        """Return device information for the monitored pool source."""
        entry = self.coordinator.config_entry
        return DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name=entry.title,
            manufacturer=self.coordinator.client.manufacturer,
            model=self.coordinator.client.server_name,
            entry_type=DeviceEntryType.SERVICE,
            **ssh_host_via_device(self.hass, entry.data.get(CONF_SSH_HOST_ENTRY)),
        )


def ssh_host_via_device(hass, entry_id: str | None) -> dict[str, Any]:
    """Return DeviceInfo keys linking to the SSH Host device it goes through."""
    if not entry_id:
        return {}
    registry = dr.async_get(hass)
    identifier = ("ssh_host", entry_id)
    if hasattr(registry, "async_get_device_by_identifier"):  # HA 2026.12+
        device = registry.async_get_device_by_identifier(identifier, entry_id)
    else:
        device = registry.async_get_device(identifiers={identifier})
    if device is None:
        return {}
    # HA 2026.12 links by device id; older versions take the identifier.
    if "via_device_id" in DeviceInfo.__annotations__:
        return {"via_device_id": device.id}
    return {"via_device": ("ssh_host", entry_id)}
