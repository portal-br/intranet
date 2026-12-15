from pytest_plone import fixtures_factory

from project.testing import FUNCTIONAL_TESTING, INTEGRATION_TESTING

pytest_plugins = ["pytest_plone"]


globals().update(
    fixtures_factory(
        (
            (FUNCTIONAL_TESTING, "functional"),
            (INTEGRATION_TESTING, "integration"),
        )
    )
)
