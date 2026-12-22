"""Enable the hardware inputs and optional cloud connection."""

from homeassistant.components.switch import SwitchEntity
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .coordinator import VentoConfigEntry, VentoEntity

PARALLEL_UPDATES = 0
SWITCHES = ("humidity_enabled", "relay_enabled", "voltage_enabled", "cloud_enabled")


async def async_setup_entry(
    hass: HomeAssistant, entry: VentoConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    async_add_entities(VentoSwitch(entry.runtime_data, key) for key in SWITCHES)


class VentoSwitch(VentoEntity, SwitchEntity):
    """Read back the device setting after every change."""

    _attr_entity_category = EntityCategory.CONFIG

    @property
    def is_on(self) -> bool:
        return self.coordinator.data.get(self._key) == 1

    async def async_turn_on(self, **kwargs) -> None:
        await self.coordinator.async_set(self._key, 1)

    async def async_turn_off(self, **kwargs) -> None:
        await self.coordinator.async_set(self._key, 0)
