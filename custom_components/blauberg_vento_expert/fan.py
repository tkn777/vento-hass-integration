"""VENTO power and the three fixed ventilation speeds."""

from typing import Any

from homeassistant.components.fan import FanEntity, FanEntityFeature
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.util.percentage import (
    ordered_list_item_to_percentage,
    percentage_to_ordered_list_item,
)

from .coordinator import VentoConfigEntry, VentoCoordinator, VentoEntity

PARALLEL_UPDATES = 0
SPEEDS = [1, 2, 3]


async def async_setup_entry(
    hass: HomeAssistant, entry: VentoConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    async_add_entities([VentoFan(entry.runtime_data)])


class VentoFan(VentoEntity, FanEntity):
    """Control the VENTO Expert fan."""

    _attr_supported_features = (
        FanEntityFeature.TURN_ON | FanEntityFeature.TURN_OFF | FanEntityFeature.SET_SPEED
    )
    _attr_speed_count = 3

    def __init__(self, coordinator: VentoCoordinator) -> None:
        super().__init__(coordinator, "power")

    @property
    def is_on(self) -> bool:
        return self.coordinator.data.get("power") == 1

    @property
    def percentage(self) -> int | None:
        if not self.is_on:
            return 0
        speed = self.coordinator.data["speed"]
        if speed == 4:
            if isinstance(raw := self.coordinator.data.get("manual_speed"), int):
                return round(raw * 100 / 255)
            return None
        return ordered_list_item_to_percentage(SPEEDS, speed)

    async def async_turn_on(
        self, percentage: int | None = None, preset_mode: str | None = None, **kwargs: Any
    ) -> None:
        if percentage:
            await self.async_set_percentage(percentage)
        else:
            await self.coordinator.async_set("power", 1)

    async def async_turn_off(self, **kwargs: Any) -> None:
        await self.coordinator.async_set("power", 0)

    async def async_set_percentage(self, percentage: int) -> None:
        if percentage == 0:
            await self.async_turn_off()
        else:
            speed = percentage_to_ordered_list_item(SPEEDS, percentage)
            await self.coordinator.async_set("speed", speed)
