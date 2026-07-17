from ember.config.settings import get_settings


def test_settings_load():

    settings = get_settings()

    assert settings.ember_name == "Ember"
    assert settings.llm_provider == "ollama"
