"""Manual speed, setpoints and timer duration settings."""

from homeassistant.components.number import NumberDeviceClass, NumberEntity, NumberMode
from homeassistant.const import PERCENTAGE, EntityCategory, UnitOfTime
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .coordinator import VentoConfigEntry, VentoCoordinator, VentoEntity
from .protocol import TIMER_FIELDS

PARALLEL_UPDATES = 0
LIMITS = {
    "manual_speed": (22, 255, None),
    "humidity_threshold": (40, 80, PERCENTAGE),
    "voltage_threshold": (5, 100, PERCENTAGE),
    "night_duration": (0, 86400, UnitOfTime.SECONDS),
    "party_duration": (0, 86400, UnitOfTime.SECONDS),
    "boost_delay": (0, 86400, UnitOfTime.SECONDS),
}


async def async_setup_entry(
    hass: HomeAssistant, entry: VentoConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    async_add_entities(VentoNumber(entry.runtime_data, key) for key in LIMITS)


class VentoNumber(VentoEntity, NumberEntity):
    """Expose a numeric VENTO setting."""

    _attr_native_step = 1

    def __init__(self, coordinator: VentoCoordinator, key: str) -> None:
        super().__init__(coordinator, key)
        self._attr_native_min_value, self._attr_native_max_value, unit = LIMITS[key]
        self._attr_native_unit_of_measurement = unit
        if key == "manual_speed":
            self._attr_mode = NumberMode.SLIDER
        else:
            self._attr_mode = NumberMode.BOX
            self._attr_entity_category = EntityCategory.CONFIG
        if key in TIMER_FIELDS:
            self._attr_device_class = NumberDeviceClass.DURATION
        elif key == "humidity_threshold":
            self._attr_device_class = NumberDeviceClass.HUMIDITY

    @property
    def available(self) -> bool:
        return super().available and (
            self._key not in TIMER_FIELDS or self.coordinator.timer_order is not None
        )

    @property
    def native_value(self) -> int | None:
        return self.coordinator.data.get(self._key)

    async def async_set_native_value(self, value: float) -> None:
        await self.coordinator.async_set(self._key, round(value))
