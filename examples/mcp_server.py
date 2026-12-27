"""Optional local stdio MCP server. Read-only synthetic catalog."""
from mcp.server.fastmcp import FastMCP
mcp = FastMCP("learning-catalog")

@mcp.tool()
def find_training_order(order_id: str) -> dict:
    """Look up a synthetic training order by exact ID, O-100 or O-200; no real accounts."""
    orders = {"O-100":35, "O-200":120}
    if order_id not in orders:
        return {"ok":False,"errorCategory":"validation","isRetryable":False,"description":"Unknown training ID"}
    return {"ok":True,"order_id":order_id,"amount":orders[order_id]}

@mcp.resource("training://policies/credit")
def credit_policy() -> str:
    """Synthetic policy reference, not an executable operation."""
    return "Training only: require human review for amounts of $50 or more."

if __name__ == "__main__": mcp.run(transport="stdio")
