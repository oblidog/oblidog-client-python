from __future__ import annotations

from collections.abc import Mapping
from datetime import datetime
from typing import Any, Self
from uuid import UUID

from attrs import define, field

from .generated.models.category_data_schema_proposal_public_proposed_schema import (
    CategoryDataSchemaProposalPublicProposedSchema,
)


@define
class CategoryDataSchemaProposalPublic:
    """A proposal awaiting review for the category bound to the connection key.

    ``integration_id`` identifies the submitting integration on Ledger v0.28.0
    and later. It is ``None`` when an older Ledger omits it.
    """

    base_version: int
    id: UUID
    integration_name: str
    proposed_schema: CategoryDataSchemaProposalPublicProposedSchema
    submitted_at: datetime
    integration_id: UUID | None = None
    additional_properties: dict[str, Any] = field(init=False, factory=dict)

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> Self:
        """Parse proposals from current and earlier Ledger releases."""
        values = dict(data)
        integration_id = values.pop("integration_id", None)
        proposal = cls(
            base_version=values.pop("base_version"),
            id=UUID(values.pop("id")),
            integration_name=values.pop("integration_name"),
            proposed_schema=CategoryDataSchemaProposalPublicProposedSchema.from_dict(
                values.pop("proposed_schema")
            ),
            submitted_at=datetime.fromisoformat(values.pop("submitted_at")),
            integration_id=UUID(integration_id) if integration_id is not None else None,
        )
        proposal.additional_properties = values
        return proposal

    def to_dict(self) -> dict[str, Any]:
        """Serialize the proposal, including any unrecognized response fields."""
        result = {
            **self.additional_properties,
            "base_version": self.base_version,
            "id": str(self.id),
            "integration_name": self.integration_name,
            "proposed_schema": self.proposed_schema.to_dict(),
            "submitted_at": self.submitted_at.isoformat(),
        }
        if self.integration_id is not None:
            result["integration_id"] = str(self.integration_id)
        return result

    @property
    def additional_keys(self) -> list[str]:
        """Return the names of unrecognized response fields."""
        return list(self.additional_properties)

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
