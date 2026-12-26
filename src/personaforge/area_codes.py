"""Geographic calling codes for a U.S. place and its selected ZIP."""

from .zip_codes import _codes


def area_codes(city: str, state: str, postal: str = "") -> tuple[str, ...]:
    """Only legacy profiles without a ZIP may use the wider city list."""
    codes = {}
    for item in _codes(city, state):
        if not postal or item[:5] == postal:
            for code in item[6:].split(","):
                codes[code] = None
    return tuple(codes)
