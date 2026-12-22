"""Reset the filter maintenance indicator."""

from homeassistant.components.button import ButtonEntity
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .coordinator import VentoConfigEntry, VentoCoordinator, VentoEntity

PARALLEL_UPDATES = 0


async def async_setup_entry(
    hass: HomeAssistant, entry: VentoConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    async_add_entities([VentoResetFilter(entry.runtime_data)])


class VentoResetFilter(VentoEntity, ButtonEntity):
    """Reset the indicator after filter maintenance."""

    _attr_entity_category = EntityCategory.CONFIG

    def __init__(self, coordinator: VentoCoordinator) -> None:
        super().__init__(coordinator, "filter_due")
        self._attr_unique_id = f"{coordinator.entry_id}_reset_filter"
        self._attr_translation_key = "reset_filter"

    @property
    def suggested_object_id(self) -> str:
        return "reset_filter"

    async def async_press(self) -> None:
        await self.coordinator.async_set("reset_filter", 0)
