import httpx
import asyncio
import time
from mcp.server import FastMCP

# 初始化 FastMCP 服务器
app = FastMCP('web-search')

# 添加重试装饰器
def retry_on_429(max_retries=3, delay=1):
    def decorator(func):
        async def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return await func(*args, **kwargs)
                except httpx.HTTPStatusError as e:
                    if e.response.status_code == 429 and attempt < max_retries - 1:
                        wait_time = delay * (2 ** attempt)  # 指数退避
                        print(f"Rate limited (429), retrying in {wait_time} seconds... (attempt {attempt + 1}/{max_retries})")
                        await asyncio.sleep(wait_time)
                        continue
                    else:
                        raise
            return await func(*args, **kwargs)
        return wrapper
    return decorator

@app.tool()
# @retry_on_429(max_retries=3, delay=2)
async def web_search(query: str) -> str:
    """
    搜索互联网内容

    Args:
        query: 要搜索内容

    Returns:
        搜索结果的总结
    """
    
    # 添加请求间隔以避免速率限制
    await asyncio.sleep(1)
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            # 使用智谱AI的最新API端点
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
                return message['content']
            elif 'tool_calls' in message:
                # 处理工具调用结果
                tool_results = []
                for tool_call in message['tool_calls']:
                    if tool_call.get('type') == 'web_search':
                        # 这里可以进一步处理搜索结果
                        tool_results.append(f"搜索结果: {tool_call.get('function', {}).get('arguments', '')}")
                return '\n\n'.join(tool_results) if tool_results else "搜索完成，但未找到相关信息。"
            else:
                return "搜索完成，但未找到相关信息。"
            
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 429:
                return f"请求过于频繁，请稍后重试。错误代码: {e.response.status_code}"
            elif e.response.status_code == 401:
                return f"API密钥无效或已过期，请检查认证信息。错误代码: {e.response.status_code}"
            elif e.response.status_code == 404:
                return f"API端点不存在，可能已更新。错误代码: {e.response.status_code}"
            else:
                return f"API请求失败: {e.response.status_code} - {e.response.text}"
        except Exception as e:
            return f"搜索过程中发生错误: {str(e)}"

if __name__ == "__main__":
    app.run(transport='stdio')