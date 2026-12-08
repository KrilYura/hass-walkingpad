"""WalkingPad button entities."""

from __future__ import annotations

from homeassistant.components.button import ButtonEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import WalkingPadConfigEntry
from .coordinator import WalkingPadCoordinator
from .entity import WalkingPadEntity

UPDATE_SENSORS_KEY = "walkingpad_update_sensors"


async def async_setup_entry(
    hass: HomeAssistant,
    entry: WalkingPadConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the WalkingPad button entities."""
    coordinator = entry.runtime_data.coordinator
    async_add_entities([WalkingPadUpdateSensorsButton(coordinator)])


class WalkingPadUpdateSensorsButton(WalkingPadEntity, ButtonEntity):
    """Button that triggers an immediate WalkingPad status/sensor refresh."""

    _attr_translation_key = UPDATE_SENSORS_KEY
    _attr_icon = "mdi:refresh"

    def __init__(self, coordinator: WalkingPadCoordinator) -> None:
        """Initialize the update sensors button."""
        super().__init__(coordinator, UPDATE_SENSORS_KEY)

    @property
    def available(self) -> bool:
        """Button stays available in every connection mode."""
        return True

    async def async_press(self) -> None:
        """Request a status update from the WalkingPad."""
        await self.coordinator.async_request_refresh()
