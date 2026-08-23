from mcp.server import MCPServer
from mcp.types import ToolAnnotations


mcp = MCPServer("incident-monitoring")


@mcp.tool(
    annotations=ToolAnnotations(
        read_only_hint=True,
        open_world_hint=False,
    )
)
def get_alert(alert_id: str) -> dict:
    """Get details for a production alert."""

    return {
        "id": alert_id,
        "service": "checkout",
        "severity": "critical",
        "summary": "Checkout error rate exceeded 20%",
        "started_at": "2026-08-23T15:02:00Z",
    }


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="127.0.0.1",
        port=8000,
        stateless_http=True,
        json_response=True,
    )