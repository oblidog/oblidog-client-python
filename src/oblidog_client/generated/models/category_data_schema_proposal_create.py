from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.category_data_schema_proposal_create_schema import (
        CategoryDataSchemaProposalCreateSchema,
    )


T = TypeVar("T", bound="CategoryDataSchemaProposalCreate")


@_attrs_define
class CategoryDataSchemaProposalCreate:
    """
    Attributes:
        expected_active_version (int):
        schema (CategoryDataSchemaProposalCreateSchema):
    """

    expected_active_version: int
    schema: CategoryDataSchemaProposalCreateSchema

    def to_dict(self) -> dict[str, Any]:
        expected_active_version = self.expected_active_version

        schema = self.schema.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expected_active_version": expected_active_version,
                "schema": schema,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.category_data_schema_proposal_create_schema import (
            CategoryDataSchemaProposalCreateSchema,
        )

        d = dict(src_dict)
        expected_active_version = d.pop("expected_active_version")

        schema = CategoryDataSchemaProposalCreateSchema.from_dict(d.pop("schema"))

        category_data_schema_proposal_create = cls(
            expected_active_version=expected_active_version,
            schema=schema,
        )

        return category_data_schema_proposal_create
