"""Base entity for the FRITZ!Box Monitor integration."""

from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN, NAME
from .coordinator import FritzBoxMonitorCoordinator


class FritzBoxMonitorEntity(CoordinatorEntity[FritzBoxMonitorCoordinator]):
    """Base class for FRITZ!Box Monitor entities."""

    _attr_has_entity_name = True

    def __init__(self, coordinator: FritzBoxMonitorCoordinator) -> None:
        """Initialize the entity."""
        super().__init__(coordinator)
        status = coordinator.data

        # Keyword-only construction: setting a field by key is deprecated
        # on Home Assistant 2026.12 (dict-style DeviceInfo mapping layer)
        # and breaks in 2027.12, while attribute assignment requires the
        # DeviceInfo dataclass of 2026.11+, so neither form supports the
        # documented floor of Home Assistant 2026.10.
        if status.os_version is None:
            self._attr_device_info = DeviceInfo(
                identifiers={(DOMAIN, status.mac)},
                manufacturer="AVM",
                model=status.model,
                name=NAME,
                serial_number=status.mac,
            )
        else:
            self._attr_device_info = DeviceInfo(
                identifiers={(DOMAIN, status.mac)},
                manufacturer="AVM",
                model=status.model,
                name=NAME,
                serial_number=status.mac,
                sw_version=status.os_version,
            )
