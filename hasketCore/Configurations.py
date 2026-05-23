"""Configurations.py

Holds the definition for the object configurations.

"""
from hasketCore.ConfigurationIO import ConfigurationIO

GHCI_TOKEN: str     = "ghci"
ACTIVE_TOKEN: str   = "active"
INACTIVE_TOKEN: str = "inactive"
TITLE_TOKEN: str    = "title"
VERSION_TOKEN: str  = "version"


class PanelConfigurations:
    def __init__(self):
        pass


class Configurations:
    GHCI_LOCATION: str | None = None

    ## defaults
    STATE_INACTIVE = "#D0D0D0"
    STATE_ACTIVE = "#FFFFFF"
    WINDOW_TITLE = "Hasket"
    VERSION = "1.1"

    @staticmethod
    def setGHCILocation(GHCILoc: str) -> None:
        Configurations.GHCI_LOCATION = GHCILoc

    @staticmethod
    def setInactive(inactiveColour: int) -> None:
        Configurations.STATE_INACTIVE = inactiveColour

    @staticmethod
    def setActive(activeColour: str) -> None:
        Configurations.STATE_ACTIVE = activeColour

    @staticmethod
    def setTitle(title: str) -> None:
        Configurations.WINDOW_TITLE = title

    @staticmethod
    def setVersion(version: str) -> None:
        Configurations.VERSION = version

    @staticmethod
    def loadConfigurationsFromFile() -> None:
        configurationSet = ConfigurationIO.readConfigFile()
        if not configurationSet:
            return
        for (key, value) in configurationSet.items():
            if key == GHCI_TOKEN:
                Configurations.setGHCILocation(value)
            elif key == ACTIVE_TOKEN:
                Configurations.setActive(value)
            elif key == INACTIVE_TOKEN:
                Configurations.setInactive(value)
            elif key == TITLE_TOKEN:
                Configurations.setTitle(value)
            elif key == VERSION_TOKEN:
                Configurations.setVersion(value)



