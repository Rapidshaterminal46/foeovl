# free signals: https://194-242-56-10.sslip.io/m/gh
"""Small compatibility imports for the supported Python range."""

from __future__ import annotations

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover - exercised on Python 3.10
    import tomli as tomllib


__all__ = ["tomllib"]
