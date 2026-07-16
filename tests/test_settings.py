from assistant.config.settings import get_settings

def test_settings():
	settings = get_settings()

	assert settings.assistant_name

