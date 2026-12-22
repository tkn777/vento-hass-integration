"""Warnings, boost and hardware-input states."""

from homeassistant.components.binary_sensor import (
    BinarySensorDeviceClass,
    BinarySensorEntity,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .coordinator import VentoConfigEntry, VentoCoordinator, VentoEntity

INDICATORS = (
    "alarm", "filter_due", "boost", "humidity_triggered",
    "relay_triggered", "voltage_triggered",
)


async def async_setup_entry(
    hass: HomeAssistant, entry: VentoConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    async_add_entities(VentoIndicator(entry.runtime_data, key) for key in INDICATORS)


class VentoIndicator(VentoEntity, BinarySensorEntity):
    """Expose the reported state of one status indicator."""

    def __init__(self, coordinator: VentoCoordinator, key: str) -> None:
        super().__init__(coordinator, key)
        if key in ("alarm", "filter_due"):
            self._attr_device_class = BinarySensorDeviceClass.PROBLEM

    @property
    def is_on(self) -> bool:
        return bool(self.coordinator.data.get(self._key))
