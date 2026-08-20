# pylint: disable=C0103,W0212
"""Unit tests for search models and SearchObjectType enum."""

import pytest

from smartsheet.models.search_response import SearchResponse
from smartsheet.models.search_result_item import SearchResultItem
from smartsheet.models.enums.search_object_type import SearchObjectType


# ---------------------------------------------------------------------------
# SearchObjectType enum
# ---------------------------------------------------------------------------

class TestSearchObjectType:

    def test_all_nine_types_exist(self):
        expected = {
            "GRID_ROW", "ATTACHMENT", "SHEET", "WORKSPACE",
            "FORM", "COLLECTION_TITLE", "PORTFOLIO_TITLE",
            "PROJECT_TITLE", "SCENARIO_PLAN_TITLE",
        }
        actual = {member.value for member in SearchObjectType}
        assert actual == expected

    def test_values_are_upper_snake_case(self):
        for member in SearchObjectType:
            assert member.value == member.value.upper()


# ---------------------------------------------------------------------------
# SearchResultItem deserialization
# ---------------------------------------------------------------------------

class TestSearchResultItemBaseFields:

    def _item(self, props):
        return SearchResultItem(props)

    def test_grid_row_base_fields(self):
        item = self._item({
            "objectType": "GRID_ROW",
            "objectId": 7654321,
            "text": "Q3 budget forecast",
            "workspaceId": "9876543",
            "containerId": "1234567",
            "modifyDateTime": 1720000000000,
        })
        assert item.object_type == "GRID_ROW"
        assert item.object_id == 7654321
        assert item.text == "Q3 budget forecast"
        assert item.workspace_id == "9876543"
        assert item.container_id == "1234567"
        assert item.modify_date_time == 1720000000000

    def test_all_nine_object_types_accepted(self):
        for type_value in [
            "GRID_ROW", "ATTACHMENT", "SHEET", "WORKSPACE",
            "FORM", "COLLECTION_TITLE", "PORTFOLIO_TITLE",
            "PROJECT_TITLE", "SCENARIO_PLAN_TITLE",
        ]:
            item = self._item({"objectType": type_value, "objectId": 1})
            assert item.object_type == type_value

    def test_legacy_lowercase_types_still_accepted(self):
        for type_value in ["row", "sheet", "attachment", "workspace", "folder"]:
            item = self._item({"objectType": type_value, "objectId": 1})
            assert item.object_type == type_value


class TestSearchResultItemTypeSpecificFields:

    def test_primary_column_cell_text_populated_for_grid_row(self):
        item = SearchResultItem({
            "objectType": "GRID_ROW",
            "objectId": 7654321,
            "text": "Q3 forecast",
            "primaryColumnCellText": "Budget Review",
        })
        assert item.primary_column_cell_text == "Budget Review"
        assert item.attachment_source is None
        assert item.is_template is None

    def test_attachment_fields_populated_for_attachment(self):
        item = SearchResultItem({
            "objectType": "ATTACHMENT",
            "objectId": 8765432,
            "text": "forecast.xlsx",
            "attachmentSource": "GRIDROW",
            "attachmentDescription": "Monthly budget spreadsheet",
        })
        assert item.attachment_source == "GRIDROW"
        assert item.attachment_description == "Monthly budget spreadsheet"
        assert item.primary_column_cell_text is None
        assert item.is_template is None

    def test_is_template_false_for_regular_sheet(self):
        item = SearchResultItem({
            "objectType": "SHEET",
            "objectId": 1234567,
            "text": "Budget Forecast 2026",
            "isTemplate": False,
        })
        assert item.is_template is False
        assert item.primary_column_cell_text is None
        assert item.attachment_source is None

    def test_is_template_true_for_template_sheet(self):
        item = SearchResultItem({
            "objectType": "SHEET",
            "objectId": 2345678,
            "text": "Budget Template",
            "isTemplate": True,
        })
        assert item.is_template is True

    def test_new_types_have_no_type_specific_fields(self):
        for type_value in ["FORM", "COLLECTION_TITLE", "PORTFOLIO_TITLE",
                           "PROJECT_TITLE", "SCENARIO_PLAN_TITLE", "WORKSPACE"]:
            item = SearchResultItem({"objectType": type_value, "objectId": 1, "text": "foo"})
            assert item.primary_column_cell_text is None
            assert item.attachment_source is None
            assert item.attachment_description is None
            assert item.is_template is None


# ---------------------------------------------------------------------------
# SearchResponse deserialization
# ---------------------------------------------------------------------------

class TestSearchResponse:

    def _response(self, props):
        return SearchResponse(props)

    def test_total_count(self):
        resp = self._response({"totalCount": 3, "searchResults": []})
        assert resp.total_count == 3

    def test_empty_results(self):
        resp = self._response({"totalCount": 0, "searchResults": [], "workspaces": []})
        assert resp.total_count == 0
        assert len(resp.search_results) == 0

    def test_search_results_deserialized(self):
        resp = self._response({
            "totalCount": 2,
            "searchResults": [
                {"objectType": "GRID_ROW", "objectId": 111, "text": "row result",
                 "primaryColumnCellText": "My Row"},
                {"objectType": "FORM", "objectId": 222, "text": "form result"},
            ],
        })
        assert resp.total_count == 2
        assert len(resp.search_results) == 2
        assert resp.search_results[0].object_type == "GRID_ROW"
        assert resp.search_results[0].primary_column_cell_text == "My Row"
        assert resp.search_results[1].object_type == "FORM"

    def test_personal_workspace_id_null(self):
        resp = self._response({
            "totalCount": 0,
            "searchResults": [],
            "personalWorkspaceId": None,
        })
        assert resp.personal_workspace_id is None

    def test_all_nine_types_in_response(self):
        items = [
            {"objectType": t, "objectId": i, "text": f"{t} result"}
            for i, t in enumerate([
                "GRID_ROW", "ATTACHMENT", "SHEET", "WORKSPACE",
                "FORM", "COLLECTION_TITLE", "PORTFOLIO_TITLE",
                "PROJECT_TITLE", "SCENARIO_PLAN_TITLE",
            ])
        ]
        resp = self._response({"totalCount": 9, "searchResults": items})
        assert resp.total_count == 9
        types = [item.object_type for item in resp.search_results]
        assert "GRID_ROW" in types
        assert "SCENARIO_PLAN_TITLE" in types
        assert len(types) == 9
