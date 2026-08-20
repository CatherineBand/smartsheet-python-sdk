# pylint: disable=C0111,R0902,R0904,R0912,R0913,R0915,E1101
# Smartsheet Python SDK.
#
# Copyright 2026 Smartsheet.com, Inc.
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

from ..types import Number, String, TypedList, json
from ..util import deserialize, serialize
from .search_result_item import SearchResultItem


class SearchResponse:

    """Top-level response returned by the search endpoint (unified search-service schema).

    Attributes:
        search_results: List of matched items (maps to ``searchResults`` in JSON).
        total_count: Number of items returned in ``search_results``.
        workspaces: Workspaces associated with the results.
        personal_workspace_id: The authenticated user's personal workspace ID,
            if present in results.

    Example::

        result = smartsheet_client.Search.search("budget")
        for item in result.search_results:
            print(item.object_type, item.object_id, item.text)
            if item.object_type == "GRID_ROW":
                print("  primary column:", item.primary_column_cell_text)
            elif item.object_type == "ATTACHMENT":
                print("  source:", item.attachment_source)
            elif item.object_type == "SHEET":
                print("  is template:", item.is_template)
    """

    def __init__(self, props=None, base_obj=None):
        """Initialize the SearchResponse model."""
        self._base = None
        if base_obj is not None:
            self._base = base_obj

        self._search_results = TypedList(SearchResultItem)
        self._total_count = Number()
        self._workspaces = TypedList(dict)
        self._personal_workspace_id = String()

        if props:
            deserialize(self, props)

        # requests package Response object
        self.request_response = None

    @property
    def search_results(self):
        return self._search_results

    @search_results.setter
    def search_results(self, value):
        self._search_results.load(value)

    @property
    def total_count(self):
        return self._total_count.value

    @total_count.setter
    def total_count(self, value):
        self._total_count.value = value

    @property
    def workspaces(self):
        return self._workspaces

    @workspaces.setter
    def workspaces(self, value):
        self._workspaces.load(value)

    @property
    def personal_workspace_id(self):
        return self._personal_workspace_id.value

    @personal_workspace_id.setter
    def personal_workspace_id(self, value):
        self._personal_workspace_id.value = value

    def to_dict(self):
        return serialize(self)

    def to_json(self):
        return json.dumps(self.to_dict())

    def __str__(self):
        return self.to_json()
