# pylint: disable=C0111,R0902,R0913
# Smartsheet Python SDK.
#
# Copyright 2016 Smartsheet.com, Inc.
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

from typing import Union

import logging
from datetime import datetime

from .util import fresh_operation
from .models import Error, SearchResponse


class Search:

    """Class for handling Search operations."""

    def __init__(self, smartsheet_obj):
        """Init Search with base Smartsheet object."""
        self._base = smartsheet_obj
        self._log = logging.getLogger(__name__)

    def search(
        self, query, include=None, location=None, modified_since=None, scopes=None
    ) -> Union[SearchResponse, Error]:
        """Search all content the user can access for the specified text.

        Returns results across 9 object types. Use ``item.object_type`` to
        distinguish them and access type-specific fields:

        - ``GRID_ROW`` — row in a sheet; ``item.primary_column_cell_text``
        - ``ATTACHMENT`` — file attachment; ``item.attachment_source``, ``item.attachment_description``
        - ``SHEET`` — sheet or template; ``item.is_template``
        - ``WORKSPACE`` — workspace
        - ``FORM`` — form associated with a sheet
        - ``COLLECTION_TITLE`` — collection
        - ``PORTFOLIO_TITLE`` — portfolio
        - ``PROJECT_TITLE`` — project
        - ``SCENARIO_PLAN_TITLE`` — scenario plan

        Args:
            query (str): Text with which to perform the search.
            include (str): When set to ``'favoriteFlag'``, response indicates
                which returned items are favorites.
            location (str): When set to ``'personalWorkspace'``, limits results
                to the user's personal workspace.
            modified_since (datetime): Include only items modified on or after
                this date/time.
            scopes (str): Comma-separated list of search scope filters:
                attachments, cellData, comments, folderNames, profileFields,
                reportNames, sheetNames, sightNames, summaryFields,
                templateNames, workspaceNames.

        Returns:
            Union[SearchResponse, Error]: Search results, or an Error if the request fails.

        Example::

            result = smartsheet_client.Search.search("budget")
            for item in result.search_results:
                print(item.object_type, item.text)
        """
        _op = fresh_operation("search")
        _op["method"] = "GET"
        _op["path"] = "/search"
        _op["query_params"]["query"] = query
        _op["query_params"]["include"] = include
        _op["query_params"]["location"] = location
        _op["query_params"]["scopes"] = scopes
        if isinstance(modified_since, datetime):
            _op["query_params"]["modifiedSince"] = modified_since.isoformat()

        expected = "SearchResponse"
        prepped_request = self._base.prepare_request(_op)
        response = self._base.request(prepped_request, expected, _op)

        return response

    def search_sheet(self, sheet_id, query) -> Union[SearchResponse, Error]:
        """Search within a specific sheet for the specified text.

        Args:
            sheet_id (int): ID of the sheet to search within.
            query (str): Text with which to perform the search.

        Returns:
            Union[SearchResponse, Error]: Search results, or an Error if the request fails.

        Example::

            result = smartsheet_client.Search.search_sheet(1234567890123456, "forecast")
            for item in result.search_results:
                print(item.object_type, item.text)
        """
        _op = fresh_operation("search_sheet")
        _op["method"] = "GET"
        _op["path"] = "/search/sheets/" + str(sheet_id)
        _op["query_params"]["query"] = query

        expected = "SearchResponse"
        prepped_request = self._base.prepare_request(_op)
        response = self._base.request(prepped_request, expected, _op)

        return response
