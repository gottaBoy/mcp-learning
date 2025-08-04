import httpx
import asyncio
from mcp.server import FastMCP

# 初始化 FastMCP 服务器
app = FastMCP('web-search-alternative')

@app.tool()
async def web_search(query: str) -> str:
    """
    使用DuckDuckGo搜索互联网内容

    Args:
        query: 要搜索内容

    Returns:
        搜索结果的总结
    """
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            # 使用DuckDuckGo Instant Answer API
            response = await client.get(
                'https://api.duckduckgo.com/',
                params={
                    'q': query,
                    'format': 'json',
                    'no_html': '1',
                    'skip_disambig': '1'
                }
            )
            
            response.raise_for_status()
            data = response.json()
            
            results = []
            
            # 提取即时答案
            if data.get('Abstract'):
                results.append(f"摘要: {data['Abstract']}")
                if data.get('AbstractURL'):
                    results.append(f"来源: {data['AbstractURL']}")
            
            # 提取相关主题
            if data.get('RelatedTopics'):
                for topic in data['RelatedTopics'][:3]:  # 只取前3个
                    if isinstance(topic, dict) and topic.get('Text'):
                        results.append(f"相关: {topic['Text']}")
            
            # 如果没有即时答案，尝试提取其他信息
            if not results and data.get('Answer'):
                results.append(f"答案: {data['Answer']}")
            
            if not results:
                return f"未找到关于'{query}'的相关信息。"
            
            return '\n\n'.join(results)
            
        except httpx.HTTPStatusError as e:
            return f"搜索请求失败: {e.response.status_code} - {e.response.text}"
        except Exception as e:
            return f"搜索过程中发生错误: {str(e)}"

if __name__ == "__main__":
    app.run(transport='stdio') 