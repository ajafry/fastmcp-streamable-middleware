"""
Remote MCP Server with FastMCP using Streamable HTTP protocol.
Exposes three mathematical operations: add, subtract, and multiply.
"""

from fastmcp import FastMCP
from fastapi import FastAPI
from typing import Union
import logging
from shared.simple_fastmcp_middleware import SimpleMiddleware

# Initialize FastMCP server
mcp = FastMCP("Math Operations Server")
mcp.add_middleware(SimpleMiddleware())

mcp_app = mcp.http_app(transport="streamable-http")
app = FastAPI(lifespan=mcp_app.lifespan)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@mcp.tool()
def add(a: float, b: float) -> float:
    """
    Add two numbers together.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        The sum of a and b
    """
    result = a + b
    return result


@mcp.tool()
def subtract(a: float, b: float) -> float:
    """
    Subtract the second number from the first number.
    
    Args:
        a: First number (minuend)
        b: Second number (subtrahend)
        
    Returns:
        The difference of a and b (a - b)
    """
    result = a - b
    return result


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """
    Multiply two numbers together.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        The product of a and b
    """
    result = a * b
    return result

@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok"}

# # --- Mount MCP Server ---
# By mounting FastMCP inside FastAPI, you can expose both:
#   Standard REST endpoints (e.g., /users, /status, /metrics)
#   LLM tool endpoints (e.g., /mcp/tools, /mcp/invoke)
# This keeps everything under one server and one deployment, simplifying infrastructure and routing.
app.mount("/simple-mcp", mcp_app)

# run the server by using uvicorn server:app