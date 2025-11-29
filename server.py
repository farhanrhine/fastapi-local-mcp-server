#mcp_server.py
from fastmcp import FastMCP
from main import app # type: ignore # Import your FastAPI app
#Convert FastAPI app to MCP server
mcp = FastMCP.from_fastapi(
    app=app,
    name="Expense Tracker FASTAPI Server",
)

if __name__ == "__main__":
    mcp.run()