from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.category_data_schema_create_definition import (
        CategoryDataSchemaCreateDefinition,
    )


T = TypeVar("T", bound="CategoryDataSchemaCreate")


@_attrs_define
class CategoryDataSchemaCreate:
    """
    Attributes:
        schema (CategoryDataSchemaCreateDefinition):
    """

    schema: CategoryDataSchemaCreateDefinition

    def to_dict(self) -> dict[str, Any]:
        schema = self.schema.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "schema": schema,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.category_data_schema_create_definition import (
            CategoryDataSchemaCreateDefinition,
        )

        d = dict(src_dict)
        schema = CategoryDataSchemaCreateDefinition.from_dict(d.pop("schema"))

        category_data_schema_create = cls(
            schema=schema,
        )

        return category_data_schema_create
