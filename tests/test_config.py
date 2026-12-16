
# from forgentra.core.config import Settings
from forgentra.core.config import Settings, get_settings

def test_app_name():
    config = Settings(_env_file=None)

    assert config.APP_NAME == "FORGENTRA AI"


def test_app_version():
    config = Settings(_env_file=None)

    assert config.APP_VERSION == "0.1.0"


def test_custom_environment_variables(monkeypatch):
    monkeypatch.setenv("APP_NAME", "FORGENTRA TEST")
    monkeypatch.setenv("APP_VERSION", "0.2.0")

    config = Settings(_env_file=None)

    assert config.APP_NAME == "FORGENTRA TEST"
    assert config.APP_VERSION == "0.2.0"


def test_openai_api_key_is_optional():
    config = Settings(_env_file=None)

    assert config.OPENAI_API_KEY is None



def test_get_settings_returns_cached_instance():
    get_settings.cache_clear()

    first = get_settings()
    second = get_settings()

    assert first is second