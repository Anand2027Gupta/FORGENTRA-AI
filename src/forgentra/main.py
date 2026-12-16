
from forgentra.core.app_info import get_app_info


def main():
    app_info = get_app_info()

    print("=" * 50)
    print(f"Welcome to {app_info['name']}")
    print(f"Version: {app_info['version']}")
    print(f"Description: {app_info['description']}")
    print("=" * 50)


if __name__ == "__main__":
    main()
