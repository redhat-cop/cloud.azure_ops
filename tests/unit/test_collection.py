"""Unit tests for the cloud.azure_ops collection."""

import pathlib

from ansible_collections.cloud.azure_ops.plugins.module_utils import (
    cloud_azure_ops,
)


def test_collection_contains_roles() -> None:
    """Verify the collection ships at least one role."""
    collection_root = pathlib.Path(__file__).resolve().parents[2]
    roles = collection_root / "roles"
    assert roles.is_dir(), f"missing roles directory: {roles}"
    assert any(roles.iterdir()), "no roles found in the collection"


def test_sanitize_resource_name() -> None:
    """Verify Azure resource name sanitization."""
    assert (
        cloud_azure_ops.sanitize_resource_name("My Resource_Group")
        == "my-resource-group"
    )
    assert (
        cloud_azure_ops.sanitize_resource_name("  --Weird--Name--  ")
        == "weird-name"
    )
    assert (
        cloud_azure_ops.sanitize_resource_name("UPPER.CASE")
        == "upper-case"
    )
    assert (
        cloud_azure_ops.sanitize_resource_name("a" * 100, max_length=30)
        == "a" * 30
    )
    assert cloud_azure_ops.sanitize_resource_name("---") == ""
    assert cloud_azure_ops.sanitize_resource_name("") == ""
