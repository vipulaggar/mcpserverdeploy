from mcp.server.fastmcp import FastMCP

mcp = FastMCP("AddTwoNumbers")

@mcp.tool()
def add_two_numbers(a: int, b: int) -> int:
    """Add two numbers together"""
    return a + b
