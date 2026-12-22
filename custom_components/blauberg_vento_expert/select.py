"""Select the airflow and timer modes."""

from homeassistant.components.select import SelectEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .coordinator import VentoConfigEntry, VentoCoordinator, VentoEntity

PARALLEL_UPDATES = 0
OPTIONS = {
    "airflow": ("ventilation", "heat_recovery", "supply"),
    "timer_mode": ("normal", "night", "party"),
}


async def async_setup_entry(
    hass: HomeAssistant, entry: VentoConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    async_add_entities(VentoSelect(entry.runtime_data, key) for key in OPTIONS)


class VentoSelect(VentoEntity, SelectEntity):
    """Map named modes to their documented byte values."""

    def __init__(self, coordinator: VentoCoordinator, key: str) -> None:
        super().__init__(coordinator, key)
        self._attr_options = list(OPTIONS[key])

    @property
    def current_option(self) -> str | None:
        value = self.coordinator.data.get(self._key)
        if isinstance(value, int) and 0 <= value < len(self.options):
            return self.options[value]
        return None

    async def async_select_option(self, option: str) -> None:
        await self.coordinator.async_set(self._key, self.options.index(option))
