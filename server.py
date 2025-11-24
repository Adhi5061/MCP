from mcp.server.fastmcp import FastMCP

mcp = FastMCP("server", host="0.0.0.0", port=8000)

@mcp.tool()
def greet(name: str) -> str:
    """
    Returns a greeting message for the given name.
    Args:
        name: The name of the person to greet.
    """
    return f"Hello, {name}! Welcome to our service."

if __name__ == "__main__":
    mcp.run(transport="streamable-http" )   
    