"""Upgrade to 20261215001: Plone 6.2.4."""

from . import PROFILE
from portalbrasil.intranet.upgrades.v20261215001 import CORE_PROFILES
from portalbrasil.intranet.upgrades.v20261215001 import upgrade_core
from Products.GenericSetup.tool import SetupTool

import pytest


SOURCE = "20261202001"
DESTINATION = "20261215001"


class TestUpgrade:
    """The step from ``20261202001`` to ``20261215001``."""

    @pytest.fixture(autouse=True)
    def _setup(self, portal, setup_tool: SetupTool) -> None:
        """Put the site back at the source version."""
        self.setup_tool = setup_tool
        setup_tool.setLastVersionForProfile(PROFILE, SOURCE)

    def _steps(self) -> list[dict]:
        """Return the upgrade steps available from the source version."""
        steps: list[dict] = []
        for entry in self.setup_tool.listUpgrades(PROFILE):
            steps.extend(entry if isinstance(entry, list) else [entry])
        return steps

    def test_available(self):
        """The site at the source version is offered exactly this step."""
        steps = self._steps()

        assert [(s["ssource"], s["sdest"]) for s in steps] == [(SOURCE, DESTINATION)]

    def test_runs_pending_core_steps(self):
        """Running the step applies the pending steps of the core profile."""
        profile = CORE_PROFILES[0]
        self.setup_tool.setLastVersionForProfile(profile, "6206")

        upgrade_core(self.setup_tool)

        assert self.setup_tool.getLastVersionForProfile(profile) == ("6207",)

    def test_keeps_unrecorded_core_profile(self):
        """A core profile the site does not record is left alone."""
        profile = CORE_PROFILES[0]
        self.setup_tool.setLastVersionForProfile(profile, "unknown")

        upgrade_core(self.setup_tool)

        assert self.setup_tool.getLastVersionForProfile(profile) == "unknown"
