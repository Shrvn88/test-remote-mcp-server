from fastmcp import FastMCP
import random
import json

mcp = FastMCP("Simplpe Calculator")


@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

@mcp.tool
def random_number(min_val: int=1, max_val: int=100) -> int:
    """Generate a random number between 1 and 100."""
    
    return random.randint(min_val, max_val)


@mcp.resource("info://server")
def server_info() -> str:
    """Get server information."""
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0",
        "description": "A simple server that provides basic calculator functions and random number generation."
    }
    return json.dumps(info, indent=2)


if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)