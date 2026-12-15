"""Upgrade to 20261202001: allow versioning of Files and Images larger than 25 MiB."""

from . import PROFILE
from portalbrasil.intranet.setuphandlers import LARGE_FILE_MODIFIER
from portalbrasil.intranet.upgrades.v20261202001 import disable_large_file_guard
from Products.GenericSetup.tool import SetupTool

import pytest


SOURCE = "20261111001"
DESTINATION = "20261202001"


class TestUpgrade:
    """The step from ``20261111001`` to ``20261202001``."""

    @pytest.fixture(autouse=True)
    def _setup(self, portal, setup_tool: SetupTool) -> None:
        """Put the site back at the source version, with the guard re-enabled."""
        self.portal = portal
        self.setup_tool = setup_tool
        setup_tool.setLastVersionForProfile(PROFILE, SOURCE)
        self.modifier = portal.portal_modifier.get(LARGE_FILE_MODIFIER)
        self.title = self.modifier.title
        self.modifier.edit(enabled=True, title=self.title)

    def _steps(self) -> list[dict]:
        """Return the upgrade steps available from the source version.

        ``listUpgrades`` gives the steps of an ``upgradeSteps`` group as one
        list, and a lone ``upgradeStep`` as a bare info.
        """
        steps: list[dict] = []
        for entry in self.setup_tool.listUpgrades(PROFILE):
            steps.extend(entry if isinstance(entry, list) else [entry])
        return steps

    def test_available(self):
        """The site at the source version is offered exactly this step."""
        steps = self._steps()

        pairs = [(s["ssource"], s["sdest"]) for s in steps]

        assert (SOURCE, DESTINATION) in pairs

    def test_disables_modifier(self):
        """Running the step turns the large-file versioning guard off."""
        assert self.modifier.isEnabled() is True

        disable_large_file_guard(self.setup_tool)

        assert self.modifier.isEnabled() is False

    def test_keeps_modifier_title(self):
        """Disabling the modifier keeps its title, which ``edit`` would reset."""
        disable_large_file_guard(self.setup_tool)

        assert self.modifier.title == self.title
