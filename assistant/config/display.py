from assistant.config.settings import Settings


def display_settings(settings: Settings):

    print("\n===== Ember Configuration =====")

    print(
        f"Assistant: {settings.assistant_name}"
    )

    print(
        f"LLM Provider: {settings.llm_provider}"
    )

    print(
        f"LLM Model: {settings.llm_model}"
    )

    print(
        f"Memory Enabled: {settings.memory_enabled}"
    )

    print(
        f"Camera Enabled: {settings.camera_enabled}"
    )

    print(
        f"Voice Enabled: {settings.voice_enabled}"
    )

    print(
        f"Debug Mode: {settings.debug}"
    )

    print("===============================\n")

