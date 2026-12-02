"""Unit tests for the cloud.azure_ops collection.

The collection currently ships only roles and playbooks. This test keeps
``ansible-test units`` runnable until real unit tests are added.
"""

import pathlib


def test_collection_contains_roles() -> None:
    """Verify the collection ships at least one role."""
    collection_root = pathlib.Path(__file__).resolve().parents[2]
    roles = collection_root / "roles"
    assert roles.is_dir(), f"missing roles directory: {roles}"
    assert any(roles.iterdir()), "no roles found in the collection"
