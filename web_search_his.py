import httpx
from dataclasses import dataclass
from contextlib import asynccontextmanager

from mcp.server import FastMCP
from mcp.server.fastmcp import Context


@dataclass
# 初始化一个生命周期上下文对象
class AppContext:
    # 里面有一个字段用于存储请求历史
    histories: dict


@asynccontextmanager
async def app_lifespan(server):
    # 在 MCP 初始化时执行
    histories = {}
    try:
        # 每次通信会把这个上下文通过参数传入工具
        yield AppContext(histories=histories)
    finally:
        # 当 MCP 服务关闭时执行
        print(histories)


app = FastMCP(
    'web-search', 
    # 设置生命周期监听函数
    lifespan=app_lifespan
)


@app.tool()
# 第一个参数会被传入上下文对象
async def web_search(ctx: Context, query: str) -> str:
    """
    搜索互联网内容

    Args:
        query: 要搜索内容

    Returns:
        搜索结果的总结
    """
    # 如果之前问过同样的问题，就直接返回缓存
    histories = ctx.request_context.lifespan_context.histories
    if query in histories:
        return histories[query]

    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            # 修复API请求格式
            response = await client.post(
                'https://open.bigmodel.cn/api/paas/v4/chat/completions',
                headers={
                    'Authorization': 'Bearer 9caf99748d0e4317a727e55eddb06b94.49vN2jqJ9LJFT2SV',
                    'Content-Type': 'application/json'
                },
                json={
                    'model': 'glm-4',
                    'messages': [
                        {
                            'role': 'user', 
                            'content': f'请帮我搜索以下内容并提供相关信息：{query}'
                        }
                    ],
                    'stream': False,
                    'tools': [
                        {
                            'type': 'web_search',
                            'web_search': {
                                'enable': True
                            }
                        }
                    ],
                    'tool_choice': 'auto'
                }
            )
            
            # 检查响应状态
            response.raise_for_status()
            
            response_data = response.json()
            print(f"API Response: {response_data}")
            
            # 添加错误处理，检查响应格式
            if 'choices' not in response_data:
                error_msg = f"API响应格式错误，缺少'choices'字段: {response_data}"
                print(error_msg)
                return error_msg
            
            if not response_data['choices']:
                return "API返回空的choices数组"
            
            choice = response_data['choices'][0]
            if 'message' not in choice:
                return "API响应中缺少message字段"
            
            message = choice['message']
            
            # 处理不同的响应格式
            if 'content' in message and message['content']:
                result = message['content']
            elif 'tool_calls' in message:
                # 处理工具调用结果
                tool_results = []
                for tool_call in message['tool_calls']:
                    if tool_call.get('type') == 'web_search':
                        # 这里可以进一步处理搜索结果
                        tool_results.append(f"搜索结果: {tool_call.get('function', {}).get('arguments', '')}")
                result = '\n\n'.join(tool_results) if tool_results else "搜索完成，但未找到相关信息。"
            else:
                result = "搜索完成，但未找到相关信息。"

            # 将查询值和返回值存入到 histories 中
            ctx.request_context.lifespan_context.histories[query] = result
            return result
            
        except httpx.HTTPStatusError as e:
            error_msg = f"API请求失败: {e.response.status_code} - {e.response.text}"
            print(error_msg)
            return error_msg
        except Exception as e:
            error_msg = f"搜索过程中发生错误: {str(e)}"
            print(error_msg)
            return error_msg


if __name__ == "__main__":
    app.run()
