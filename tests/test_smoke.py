
from forgentra.core.app_info import get_app_info


def test_app_name():
    app_info = get_app_info()

    assert app_info["name"] == "FORGENTRA AI"


def test_app_version():
    app_info = get_app_info()

    assert app_info["version"] == "0.1.0"


def test_app_description():
    app_info = get_app_info()

    assert app_info["description"] == (
        "An autonomous multi-agent AI software engineering platform."
    )
