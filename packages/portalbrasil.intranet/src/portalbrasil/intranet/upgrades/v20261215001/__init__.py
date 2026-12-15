"""Upgrade to 20261215001: Plone 6.2.4."""

from portalbrasil.intranet import logger
from Products.GenericSetup.tool import SetupTool


#: Plone core profiles whose version changes between Plone 6.2.3 and 6.2.4,
#: found by comparing the metadata.xml and upgrade ZCML of each package at both
#: versions. Only ``Products.CMFPlone:plone`` (6206 -> 6207) has a new upgrade
#: step, and it is a null step in ``plone.app.upgrade``. ``plone.app.querystring``
#: (16) and ``plone.volto`` (1102) keep the versions upgraded in 20261111001.
#: The add-on profiles of the release run through the ``LocalAddonList``.
CORE_PROFILES = ("Products.CMFPlone:plone",)


def upgrade_core(setup_tool: SetupTool) -> None:
    """Run the pending upgrade steps of the Plone core profiles of 6.2.4.

    A core profile that the site does not record (``unknown``) is kept as it
    is: running its steps from there would replay every historic step.

    :param setup_tool: The ``portal_setup`` tool.
    """
    for profile_id in CORE_PROFILES:
        before = setup_tool.getLastVersionForProfile(profile_id)
        if before == "unknown":
            logger.info("Kept %s: its version is not recorded on this site", profile_id)
            continue
        setup_tool.upgradeProfile(profile_id)
        after = setup_tool.getLastVersionForProfile(profile_id)
        logger.info("Upgraded %s from %s to %s", profile_id, before, after)
