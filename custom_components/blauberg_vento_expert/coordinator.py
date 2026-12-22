"""Poll VENTO status once for all entities and serialize device commands."""

import asyncio
from datetime import timedelta
import logging

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_HOST
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import (
    CoordinatorEntity,
    DataUpdateCoordinator,
    UpdateFailed,
)

from .const import CONF_TIMER_ORDER, DOMAIN
from .protocol import (
    MASTER_ADDRESS,
    SETTINGS,
    SLAVES,
    TIMER_FIELDS,
    WRITE_COMMANDS,
    detect_timer_order,
    exchange,
    packet,
    read_control,
)

_LOGGER = logging.getLogger(__name__)
_TOGGLES = {"power", "humidity_enabled", "relay_enabled", "voltage_enabled"}

type VentoConfigEntry = ConfigEntry[VentoCoordinator]
type VentoState = dict[str, int | str]


class VentoCoordinator(DataUpdateCoordinator[VentoState]):
    """Maintain the latest state of one master."""

    def __init__(self, hass: HomeAssistant, entry: VentoConfigEntry) -> None:
        super().__init__(
            hass,
            _LOGGER,
            name=entry.title,
            config_entry=entry,
            update_interval=timedelta(seconds=30),
            always_update=False,
        )
        self.host = entry.data[CONF_HOST]
        self.entry_id = entry.entry_id
        order = entry.data.get(CONF_TIMER_ORDER, "auto")
        self.timer_order = order if order != "auto" else None
        self._lock = asyncio.Lock()
        self.device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name=entry.title,
            manufacturer="Blauberg",
            model="VENTO Expert (legacy protocol)",
        )

    async def _async_update_data(self) -> VentoState:
        try:
            async with self._lock:
                return await self._read()
        except (OSError, TimeoutError, ValueError) as err:
            raise UpdateFailed(f"VENTO {self.host}: {err}") from err

    async def _read(self, *, diagnostics: bool = True) -> VentoState:
        fields = await read_control(self.host)
        # Some firmware versions only answer the control page. Each missing
        # optional page affects its own entities, not the main fan.
        pages = [(SETTINGS, "humidity_threshold")]
        if diagnostics:
            pages.extend(((SLAVES, "slave_count"), (MASTER_ADDRESS, "master_address")))
        else:
            for key in ("slave_count", "slave_slots", "master_address"):
                if self.data and key in self.data:
                    fields[key] = self.data[key]
        for command, expected in pages:
            try:
                fields.update(await exchange(self.host, packet(command), expected))
            except (OSError, TimeoutError, ValueError) as err:
                _LOGGER.debug("Optional page %#x from %s: %r", command, self.host, err)

        if self.timer_order is None:
            self.timer_order = detect_timer_order(fields)
        for key in TIMER_FIELDS:
            if not isinstance(raw := fields.pop(key, None), bytes):
                continue
            big = int.from_bytes(raw, "big")
            little = int.from_bytes(raw, "little")
            if self.timer_order == "big" or big == little:
                seconds = big
            elif self.timer_order == "little":
                seconds = little
            else:
                continue
            if seconds <= 86400:
                fields[key] = seconds
        return fields

    async def async_set(self, key: str, value: int) -> None:
        """Send a single command and verify the resulting state."""
        try:
            async with self._lock:
                before = await self._read(diagnostics=False)
                state_key = "filter_due" if key == "reset_filter" else key
                current = before.get(state_key)
                if current is None:
                    raise HomeAssistantError(f"VENTO does not report {state_key}")
                if key in _TOGGLES and current not in (0, 1):
                    raise HomeAssistantError(f"VENTO reported an invalid {state_key}")
                if key == "timer_mode" and current not in (0, 1, 2):
                    raise HomeAssistantError("VENTO reported an invalid timer mode")

                if key != "reset_filter" and current == value and not (
                    (key == "speed" and before["power"] == 0)
                    or (key == "manual_speed" and before["speed"] != 4)
                ):
                    self.async_set_updated_data(before)
                    return

                if key in _TOGGLES or key == "reset_filter":
                    payload = b"\x00"
                elif key == "timer_mode":
                    # Selecting the active timer again cancels it.
                    payload = bytes((value or current,))
                elif key in TIMER_FIELDS:
                    if self.timer_order is None:
                        raise HomeAssistantError("VENTO timer byte order is unknown")
                    payload = value.to_bytes(3, self.timer_order)
                else:
                    payload = bytes((value,))
                await exchange(self.host, packet(WRITE_COMMANDS[key], payload))

                await asyncio.sleep(0.15)
                after = await self._read(diagnostics=False)
                if key == "speed" and after.get(key) == value and after["power"] == 0:
                    await exchange(self.host, packet(WRITE_COMMANDS["power"], b"\x00"))
                    await asyncio.sleep(0.15)
                    after = await self._read(diagnostics=False)
                self.async_set_updated_data(after)
                if (
                    after.get(state_key) != value
                    or (key == "speed" and after["power"] != 1)
                    or (key == "manual_speed" and after["speed"] != 4)
                ):
                    raise HomeAssistantError(f"VENTO did not confirm {state_key}")
        except (OSError, TimeoutError, ValueError) as err:
            raise HomeAssistantError(f"VENTO command failed: {err}") from err


class VentoEntity(CoordinatorEntity[VentoCoordinator]):
    """Associate Home Assistant entities with their VENTO master."""

    _attr_has_entity_name = True

    def __init__(self, coordinator: VentoCoordinator, key: str) -> None:
        super().__init__(coordinator)
        self._key = key
        self._attr_device_info = coordinator.device_info
        self._attr_unique_id = f"{coordinator.entry_id}_{key}"
        self._attr_translation_key = key

    @property
    def suggested_object_id(self) -> str:
        """Use a stable suffix for dashboard references in every language."""
        return self._key

    @property
    def available(self) -> bool:
        return super().available and self._key in self.coordinator.data
