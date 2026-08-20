# pylint: disable=C0111,R0902,R0904,R0912,R0913,R0915,E1101
# Smartsheet Python SDK.
#
# Copyright 2018 Smartsheet.com, Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License"): you may
# not use this file except in compliance with the License. You may obtain
# a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
# WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the
# License for the specific language governing permissions and limitations
# under the License.

from __future__ import absolute_import

from ..types import Boolean, Number, String, TypedList, json
from ..util import deserialize, serialize


class SearchResultItem:

    """Smartsheet SearchResultItem data model."""

    def __init__(self, props=None, base_obj=None):
        """Initialize the SearchResultItem model."""
        self._base = None
        if base_obj is not None:
            self._base = base_obj

        self.allowed_values = {
            "object_type": [
                # Legacy lowercase values (v2.0 API via app-core)
                "row",
                "sheet",
                "report",
                "folder",
                "workspace",
                "sight",
                "summaryField",
                "template",
                "discussion",
                "attachment",
                # New UPPER_SNAKE_CASE values (v2.0 API via search-service)
                "GRID_ROW",
                "ATTACHMENT",
                "SHEET",
                "WORKSPACE",
                "FORM",
                "COLLECTION_TITLE",
                "PORTFOLIO_TITLE",
                "PROJECT_TITLE",
                "SCENARIO_PLAN_TITLE",
            ],
            "parent_object_type": [
                "workspace",
                "folder",
                "sheet",
                "report",
                "template",
            ],
        }

        self._context_data = TypedList(str)
        self._favorite = Boolean()
        self._object_id = Number()
        self._object_type = String(accept=self.allowed_values["object_type"])
        self._parent_object_favorite = Boolean()
        self._parent_object_id = Number()
        self._parent_object_name = String()
        self._parent_object_type = String(
            accept=self.allowed_values["parent_object_type"]
        )
        self._text = String()
        # Base fields added in the unified search-service response
        self._workspace_id = String()
        self._container_id = String()
        self._modify_date_time = Number()
        # Type-specific fields — only populated for certain objectType values
        self._primary_column_cell_text = String()  # GRID_ROW only
        self._attachment_source = String()          # ATTACHMENT only
        self._attachment_description = String()     # ATTACHMENT only
        self._is_template = Boolean()               # SHEET only

        if props:
            deserialize(self, props)

    @property
    def context_data(self):
        return self._context_data

    @context_data.setter
    def context_data(self, value):
        self._context_data.load(value)

    @property
    def favorite(self):
        return self._favorite.value

    @favorite.setter
    def favorite(self, value):
        self._favorite.value = value

    @property
    def object_id(self):
        return self._object_id.value

    @object_id.setter
    def object_id(self, value):
        self._object_id.value = value

    @property
    def object_type(self):
        return self._object_type.value

    @object_type.setter
    def object_type(self, value):
        self._object_type.value = value

    @property
    def parent_object_favorite(self):
        return self._parent_object_favorite.value

    @parent_object_favorite.setter
    def parent_object_favorite(self, value):
        self._parent_object_favorite.value = value

    @property
    def parent_object_id(self):
        return self._parent_object_id.value

    @parent_object_id.setter
    def parent_object_id(self, value):
        self._parent_object_id.value = value

    @property
    def parent_object_name(self):
        return self._parent_object_name.value

    @parent_object_name.setter
    def parent_object_name(self, value):
        self._parent_object_name.value = value

    @property
    def parent_object_type(self):
        return self._parent_object_type.value

    @parent_object_type.setter
    def parent_object_type(self, value):
        self._parent_object_type.value = value

    @property
    def text(self):
        return self._text.value

    @text.setter
    def text(self, value):
        self._text.value = value

    @property
    def workspace_id(self):
        return self._workspace_id.value

    @workspace_id.setter
    def workspace_id(self, value):
        self._workspace_id.value = value

    @property
    def container_id(self):
        return self._container_id.value

    @container_id.setter
    def container_id(self, value):
        self._container_id.value = value

    @property
    def modify_date_time(self):
        return self._modify_date_time.value

    @modify_date_time.setter
    def modify_date_time(self, value):
        self._modify_date_time.value = value

    @property
    def primary_column_cell_text(self):
        """The primary-column cell value. Only populated for GRID_ROW results."""
        return self._primary_column_cell_text.value

    @primary_column_cell_text.setter
    def primary_column_cell_text(self, value):
        self._primary_column_cell_text.value = value

    @property
    def attachment_source(self):
        """The object type the attachment belongs to. Only populated for ATTACHMENT results."""
        return self._attachment_source.value

    @attachment_source.setter
    def attachment_source(self, value):
        self._attachment_source.value = value

    @property
    def attachment_description(self):
        """User-provided attachment description. Only populated for ATTACHMENT results."""
        return self._attachment_description.value

    @attachment_description.setter
    def attachment_description(self, value):
        self._attachment_description.value = value

    @property
    def is_template(self):
        """True if this sheet result is a template. Only populated for SHEET results."""
        return self._is_template.value

    @is_template.setter
    def is_template(self, value):
        self._is_template.value = value

    def to_dict(self):
        return serialize(self)

    def to_json(self):
        return json.dumps(self.to_dict())

    def __str__(self):
        return self.to_json()
