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
    _GHCI_LOCATION: str | None = None

    ## defaults
    _STATE_INACTIVE = "#D0D0D0"
    _STATE_ACTIVE = "#FFFFFF"
    _PANEL_COLOUR = "#808080"
    _ACCENT_COLOUR = "#000080"


    _WINDOW_TITLE = "Hasket"
    _VERSION = "1.1"

    @staticmethod
    def setPanelColour(panelColour: str) -> None:
        Configurations._PANEL_COLOUR = panelColour

    @staticmethod
    def setAccentColour(accentColour: str) -> None:
        Configurations._ACCENT_COLOUR = accentColour

    @staticmethod
    def setGHCILocation(GHCILoc: str) -> None:
        Configurations._GHCI_LOCATION = GHCILoc

    @staticmethod
    def setInactive(inactiveColour: int) -> None:
        Configurations._STATE_INACTIVE = inactiveColour

    @staticmethod
    def setActive(activeColour: str) -> None:
        Configurations._STATE_ACTIVE = activeColour

    @staticmethod
    def setTitle(title: str) -> None:
        Configurations._WINDOW_TITLE = title

    @staticmethod
    def setVersion(version: str) -> None:
        Configurations._VERSION = version

    @staticmethod
    def getPanelColour() -> str:
        return Configurations._PANEL_COLOUR

    @staticmethod
    def getAccentColour() -> str:
        return Configurations._ACCENT_COLOUR

    @staticmethod
    def getGHCILocation() -> str:
        return Configurations._GHCI_LOCATION

    @staticmethod
    def getInactive() -> str:
        return Configurations._STATE_INACTIVE

    @staticmethod
    def getActive() -> str:
        return Configurations._STATE_ACTIVE

    @staticmethod
    def getTitle() -> str:
        return Configurations._WINDOW_TITLE

    @staticmethod
    def getVersion() -> str:
        return Configurations._VERSION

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



