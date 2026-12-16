import pytest

from pbx_catalog_check import run


def request(size):
    return {
        "api_version": "agent-pbx.agent-plugin-request/v1", "config": {"minimum_tools": 45},
        "inputs": {"pbx.project.workerbee_catalog_summary": {"tool_count": size}},
    }


def test_alert_and_exact_resolution():
    assert run(request(42))["alert_key"] == "catalog-below-minimum"
    assert run(request(45))["resolved_alert_keys"] == ["catalog-below-minimum"]


def test_unknown_request_rejected():
    with pytest.raises(ValueError, match="unsupported"):
        run({**request(45), "api_version": "v0"})
