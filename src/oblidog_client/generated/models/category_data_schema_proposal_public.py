from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.category_data_schema_proposal_public_proposed_schema import (
        CategoryDataSchemaProposalPublicProposedSchema,
    )


T = TypeVar("T", bound="CategoryDataSchemaProposalPublic")


@_attrs_define
class CategoryDataSchemaProposalPublic:
    """
    Attributes:
        base_version (int):
        id (UUID):
        integration_id (UUID):
        integration_name (str):
        proposed_schema (CategoryDataSchemaProposalPublicProposedSchema):
        submitted_at (datetime.datetime):
    """

    base_version: int
    id: UUID
    integration_id: UUID
    integration_name: str
    proposed_schema: CategoryDataSchemaProposalPublicProposedSchema
    submitted_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        base_version = self.base_version

        id = str(self.id)

        integration_id = str(self.integration_id)

        integration_name = self.integration_name

        proposed_schema = self.proposed_schema.to_dict()

        submitted_at = self.submitted_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "base_version": base_version,
                "id": id,
                "integration_id": integration_id,
                "integration_name": integration_name,
                "proposed_schema": proposed_schema,
                "submitted_at": submitted_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.category_data_schema_proposal_public_proposed_schema import (
            CategoryDataSchemaProposalPublicProposedSchema,
        )

        d = dict(src_dict)
        base_version = d.pop("base_version")

        id = UUID(d.pop("id"))

        integration_id = UUID(d.pop("integration_id"))

        integration_name = d.pop("integration_name")

        proposed_schema = CategoryDataSchemaProposalPublicProposedSchema.from_dict(
            d.pop("proposed_schema")
        )

        submitted_at = datetime.datetime.fromisoformat(d.pop("submitted_at"))

        category_data_schema_proposal_public = cls(
            base_version=base_version,
            id=id,
            integration_id=integration_id,
            integration_name=integration_name,
            proposed_schema=proposed_schema,
            submitted_at=submitted_at,
        )

        category_data_schema_proposal_public.additional_properties = d
        return category_data_schema_proposal_public

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
