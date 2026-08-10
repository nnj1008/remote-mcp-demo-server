import random

from fastmcp import FastMCP



# Create a FastMCP server instance

mcp = FastMCP(name="Simple Calculator Server 1")





@mcp.tool()

def roll_new_dice(n_dice: int = 1) -> list[int]:

    """

    Roll n_dice 6-sided dice and return the results.

    """

    return [random.randint(1, 6) for _ in range(n_dice)]





@mcp.tool()

def add_numbers(a: float, b: float) -> float:

    """

    Add two numbers together.

    """

    return a + b


if __name__ == "__main__":

    # For remote MCP server, use HTTP transport

    mcp.run(transport="http", host="0.0.0.0", port=8000)
