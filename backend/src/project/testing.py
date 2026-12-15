"""Test layers of the backend project: the add-on, installed in a site."""

from plone.app.testing import (
    FunctionalTesting,
    IntegrationTesting,
    PloneSandboxLayer,
    applyProfile,
)
from plone.testing.zope import WSGI_SERVER_FIXTURE
from portalbrasil.intranet.testing import FIXTURE as ADDON_FIXTURE


class ProjectLayer(PloneSandboxLayer):
    """Load the project package and apply its profile to the site."""

    defaultBases = (ADDON_FIXTURE,)

    def setUpZope(self, app, configurationContext):
        """Load the ZCML of the project package.

        :param app: The Zope application root.
        :param configurationContext: The ZCML configuration context.
        """
        import project

        self.loadZCML(package=project, context=configurationContext)

    def setUpPloneSite(self, portal):
        """Install the project profile in the test site.

        :param portal: The Plone site.
        """
        applyProfile(portal, "project:default")


FIXTURE = ProjectLayer()

INTEGRATION_TESTING = IntegrationTesting(
    bases=(FIXTURE,),
    name="project:IntegrationTesting",
)

FUNCTIONAL_TESTING = FunctionalTesting(
    bases=(FIXTURE, WSGI_SERVER_FIXTURE),
    name="project:FunctionalTesting",
)
