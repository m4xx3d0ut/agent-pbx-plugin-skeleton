"""Sample plugin with no controller or network imports."""


def run(request):
    if request["api_version"] != "agent-pbx.agent-plugin-request/v1":
        raise ValueError("unsupported request contract")
    observed = request["inputs"]["pbx.project.workerbee_catalog_summary"]["tool_count"]
    minimum = request["config"]["minimum_tools"]
    result = {"api_version": "agent-pbx.agent-plugin-result/v1"}
    if observed < minimum:
        return {
            **result, "level": "warning", "summary": f"Catalog has {observed} tools. Expected at least {minimum}.",
            "alert_key": "catalog-below-minimum",
        }
    return {
        **result, "level": "ok", "summary": f"Catalog has {observed} tools.",
        "resolved_alert_keys": ["catalog-below-minimum"],
    }
