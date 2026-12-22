"""Blauberg VENTO Expert integration."""

from homeassistant.const import Platform
from homeassistant.core import HomeAssistant

from .coordinator import VentoConfigEntry, VentoCoordinator

PLATFORMS = (
    Platform.FAN,
    Platform.SELECT,
    Platform.NUMBER,
    Platform.SWITCH,
    Platform.SENSOR,
    Platform.BINARY_SENSOR,
    Platform.BUTTON,
)


async def async_setup_entry(hass: HomeAssistant, entry: VentoConfigEntry) -> bool:
    """Load one VENTO master and its entities."""
    coordinator = VentoCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()
    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: VentoConfigEntry) -> bool:
    """Unload this master and stop polling when its entities are removed."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
