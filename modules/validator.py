import requests


def validate_profile(platform, url, headers, timeout):
    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=timeout,
            allow_redirects=True
        )

        if response.status_code == 200:
            status = "ACCESSIBLE"
        elif response.status_code == 404:
            status = "NOT FOUND"
        else:
            status = "UNKNOWN"

        return {
            "platform": platform,
            "url": url,
            "status": status,
            "http_code": response.status_code
        }

    except requests.RequestException as error:
        return {
            "platform": platform,
            "url": url,
            "status": "ERROR",
            "error": str(error)
        }