HOMEPAGE = "https://wan27.org"
DOCUMENTATION = "https://wan27.org/docs"
PACKAGE = "wan27-org"
REPOSITORY = "https://github.com/youram470-art/wan27-org-python"


def hello() -> str:
    return "hello from wan27.org"


def get_site_info() -> dict:
    return {
        "name": "wan27.org",
        "homepage": HOMEPAGE,
        "documentation": DOCUMENTATION,
        "package": PACKAGE,
        "repository": REPOSITORY,
    }
