class TestSetup:
    def test_project_profile_installed(self, portal):
        """O perfil do projeto está instalado no site."""
        setup = portal.portal_setup
        assert setup.getLastVersionForProfile("project:default") == ("1000",)

    def test_addon_installed(self, portal):
        """O perfil do projeto instala o portalbrasil.intranet."""
        setup = portal.portal_setup
        version = setup.getLastVersionForProfile("portalbrasil.intranet:default")
        assert version != "unknown"
