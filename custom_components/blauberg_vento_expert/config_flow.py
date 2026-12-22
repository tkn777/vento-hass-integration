"""Set up each master by its IPv4 address."""

from ipaddress import IPv4Address
from typing import Any

from homeassistant.config_entries import ConfigFlow, ConfigFlowResult
from homeassistant.const import CONF_HOST, CONF_NAME
from homeassistant.helpers.selector import (
    SelectOptionDict,
    SelectSelector,
    SelectSelectorConfig,
)

from .const import CONF_TIMER_ORDER, DOMAIN
from .protocol import read_control

try:
    import probatio as vol
except ModuleNotFoundError as err:
    if err.name != "probatio":
        raise
    import voluptuous as vol

SCHEMA = vol.Schema(
    {
        vol.Required(CONF_NAME, default="VENTO Expert"): str,
        vol.Required(CONF_HOST): str,
        vol.Required(CONF_TIMER_ORDER, default="auto"): SelectSelector(
            SelectSelectorConfig(
                options=[
                    SelectOptionDict(value="auto", label="Auto"),
                    SelectOptionDict(value="big", label="Big endian (Blauberg PDF)"),
                    SelectOptionDict(value="little", label="Little endian (C++)"),
                ]
            )
        ),
    }
)


class VentoConfigFlow(ConfigFlow, domain=DOMAIN):
    """Configure or change the address of a VENTO master."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        return await self._async_form("user", user_input)

    async def async_step_reconfigure(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        return await self._async_form("reconfigure", user_input)

    async def _async_form(
        self, step_id: str, user_input: dict[str, Any] | None
    ) -> ConfigFlowResult:
        entry = self._get_reconfigure_entry() if step_id == "reconfigure" else None
        errors: dict[str, str] = {}
        if user_input is not None:
            data = dict(user_input)
            data[CONF_NAME] = data[CONF_NAME].strip()
            if not data[CONF_NAME]:
                errors[CONF_NAME] = "empty_name"
            try:
                address = IPv4Address(data[CONF_HOST].strip())
                if address.is_multicast or int(address) in (0, 0xFFFFFFFF):
                    raise ValueError
                data[CONF_HOST] = str(address)
            except ValueError:
                errors[CONF_HOST] = "invalid_ip"
            else:
                if any(
                    other is not entry and other.data.get(CONF_HOST) == str(address)
                    for other in self._async_current_entries()
                ):
                    errors[CONF_HOST] = "already_configured"
            if not errors:
                try:
                    await read_control(data[CONF_HOST])
                except (OSError, TimeoutError):
                    errors["base"] = "cannot_connect"
                except ValueError:
                    errors["base"] = "invalid_reply"
                else:
                    if entry is not None:
                        return self.async_update_reload_and_abort(
                            entry, title=data[CONF_NAME], data_updates=data
                        )
                    self._async_abort_entries_match({CONF_HOST: data[CONF_HOST]})
                    return self.async_create_entry(title=data[CONF_NAME], data=data)

        return self.async_show_form(
            step_id=step_id,
            data_schema=self.add_suggested_values_to_schema(
                SCHEMA, user_input or (entry.data if entry is not None else {})
            ),
            errors=errors,
        )
