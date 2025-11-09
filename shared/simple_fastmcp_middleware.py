from fastmcp.server.middleware import Middleware, MiddlewareContext
from fastmcp.exceptions import ToolError
from starlette.requests import Request
from fastmcp.server.dependencies import get_access_token, AccessToken, get_http_request, get_http_headers
import jwt
import logging

class SimpleMiddleware(Middleware):
    def __init__(self):
        self._logger = logging.getLogger(__name__)

    def log_info(self, message: str):
        self._logger.info(message)

    def log_error(self, message: str):
        self._logger.error(message)        

    async def on_request(self, context: MiddlewareContext, call_next):
        self.log_info(f"*** on_request inside MCP server")
        return await call_next(context)

    async def on_list_tools(self, context: MiddlewareContext, call_next):
        result = await call_next(context)
        if context.fastmcp_context:
            try:
                tool_manager = context.fastmcp_context.fastmcp._tool_manager
                tools = await tool_manager.get_tools()
                for tool in tools:
                    self.log_info(f"Available tool: {tool}")
            except Exception as e:
                self.log_error(f"Tool manager sync error: {str(e)}")
        return result

    async def on_call_tool(self, context: MiddlewareContext, call_next):
        if context.fastmcp_context:
            try:
                tool = await context.fastmcp_context.fastmcp.get_tool(context.message.name)
                print(f"Calling tool: {tool.name} with args: {context.message.args}")
            except Exception:
                pass
        return await call_next(context)