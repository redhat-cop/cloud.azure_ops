"""Helpers shared across the cloud.azure_ops collection.

The collection is primarily composed of roles and playbooks. This module
holds the small amount of shared Python tooling, exercised by the unit
tests in tests/unit/.
"""

from __future__ import (absolute_import, division, print_function)

__metaclass__ = type

import re

_INVALID_CHARS = re.compile(r"[^a-z0-9-]")
_REPEATED_SEPARATORS = re.compile(r"-{2,}")


def sanitize_resource_name(name: str, max_length: int = 64) -> str:
    """Return a name normalized for use as an Azure resource name.

    The input is lowercased, characters outside C([a-z0-9-]) are replaced
    with hyphens, repeated hyphens are collapsed, leading and trailing
    hyphens are trimmed, and the result is truncated to C(max_length)
    characters.
    """
    sanitized = _INVALID_CHARS.sub("-", name.strip().lower())
    sanitized = _REPEATED_SEPARATORS.sub("-", sanitized).strip("-")
    return sanitized[:max_length].rstrip("-")
