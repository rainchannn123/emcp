from os import getenv

from mcp.server import MCPServer
from mcp.server.transport_security import TransportSecuritySettings
from starlette.requests import Request
from starlette.responses import JSONResponse

mcp = MCPServer("MCP Starter", subscriptions=False)

# Register tools with @mcp.tool() before constructing the app.


@mcp.custom_route("/health", methods=["GET"])
async def health(_request: Request) -> JSONResponse:
    return JSONResponse({"status": "ok"})


hosts = ["localhost", "127.0.0.1"]
if azure_host := getenv("WEBSITE_HOSTNAME"):
    hosts.append(azure_host)

app = mcp.streamable_http_app(
    stateless_http=True,
    json_response=True,
    transport_security=TransportSecuritySettings(
        allowed_hosts=[entry for host in hosts for entry in (host, f"{host}:*")],
        allowed_origins=[],
    ),
)
