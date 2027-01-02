"""A request over the limit gets a 422 before any work starts."""

import pytest
from fastapi.testclient import TestClient

from schema_lab.api import app

LONG = "a" * 200_001


class TestRequestLimits:
    @pytest.mark.parametrize(
        ("path", "body"),
        [
            ("/extract", {"raw_text": LONG}),
            ("/extract", {"raw_text": "t", "schema_fields": [{"name": "a"}] * 101}),
            (
                "/extract",
                {
                    "raw_text": "t",
                    "schema_fields": [{"name": "a", "description": "d" * 2001}],
                },
            ),
        ],
    )
    def test_too_large_is_refused(self, path, body):
        assert TestClient(app).post(path, json=body).status_code == 422
