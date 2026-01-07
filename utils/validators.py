import re

DOMAIN_REGEX = re.compile(
    r"^(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}$"
)

def validate_domain(domain: str) -> bool:
    return bool(DOMAIN_REGEX.match(domain))
