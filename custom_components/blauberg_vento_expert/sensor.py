"""Expose measurements, runtime values and group diagnostics."""

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorStateClass,
)
from homeassistant.const import PERCENTAGE, EntityCategory, UnitOfTime
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .coordinator import VentoConfigEntry, VentoCoordinator, VentoEntity

SENSORS = (
    "humidity", "speed", "countdown", "night_duration", "party_duration",
    "boost_delay", "analog_input", "slave_count", "slave_slots", "master_address",
)


async def async_setup_entry(
    hass: HomeAssistant, entry: VentoConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    async_add_entities(VentoSensor(entry.runtime_data, key) for key in SENSORS)


class VentoSensor(VentoEntity, SensorEntity):
    """A read-only value received from the master."""

    def __init__(self, coordinator: VentoCoordinator, key: str) -> None:
        super().__init__(coordinator, key)
        if key in ("humidity", "analog_input"):
            self._attr_native_unit_of_measurement = PERCENTAGE
            self._attr_state_class = SensorStateClass.MEASUREMENT
        if key == "humidity":
            self._attr_device_class = SensorDeviceClass.HUMIDITY
        if key in ("countdown", "night_duration", "party_duration", "boost_delay"):
            self._attr_native_unit_of_measurement = UnitOfTime.SECONDS
            self._attr_device_class = SensorDeviceClass.DURATION
        if key in ("slave_count", "slave_slots", "master_address"):
            self._attr_entity_category = EntityCategory.DIAGNOSTIC

    @property
    def native_value(self) -> int | str | None:
        return self.coordinator.data.get(self._key)
