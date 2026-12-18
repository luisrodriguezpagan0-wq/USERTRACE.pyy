import requests
from config import PLATFORMS, HEADERS, TIMEOUT
from modules.validator import validate_profile


def search_username(username):
    results = []

    print("\n[+] Iniciando búsqueda USERTRACE...\n")

    for platform, template in PLATFORMS.items():
        url = template.format(username)

        result = validate_profile(
            platform,
            url,
            HEADERS,
            TIMEOUT
        )

        results.append(result)

        print(
            f"[{result['status']}] "
            f"{platform}"
        )

    return results