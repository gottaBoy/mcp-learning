# MCP Learning Project

一个基于Model Context Protocol (MCP)的学习项目，包含多种MCP服务器和客户端实现。

## 🚀 项目特性

- **多种MCP服务器实现**: 文件操作、图像处理、网络搜索等
- **完整的客户端示例**: 展示如何与MCP服务器交互
- **智能缓存机制**: 支持请求历史记录和缓存
- **错误处理**: 完善的错误处理和重试机制
- **文档完善**: 详细的使用说明和示例

## 📁 项目结构

```
mcp-learning/
├── README.md                 # 项目文档
├── pyproject.toml           # 项目配置
├── uv.lock                  # 依赖锁定文件
├── .gitignore              # Git忽略文件
├── main.py                 # 主程序入口
├── web_search.py           # 网络搜索MCP服务器
├── web_search_his.py       # 带历史记录的搜索服务器
├── web_search_alternative.py # 替代搜索实现
├── MCPClient.py            # MCP客户端实现
├── file_server.py          # 文件操作服务器
├── file_client.py          # 文件操作客户端
├── image_server.py         # 图像处理服务器
├── resource_server.py      # 资源管理服务器
├── prompt_server.py        # 提示词服务器
├── download_flux.py        # FLUX模型下载工具
├── download_flux_china.py  # 中国大陆镜像下载工具
└── check_flux_space.py     # FLUX Space检查工具
```

## 🛠️ 安装

### 前置要求

- Python 3.11+
- uv (Python包管理器)

### 安装步骤

1. **克隆项目**
```bash
git clone <your-repo-url>
cd mcp-learning
```

2. **安装依赖**
```bash
uv sync
```

3. **设置环境变量** (可选)
```bash
cp .env.example .env
# 编辑 .env 文件，添加必要的API密钥
```

## 🚀 使用方法

### 1. 网络搜索服务器

#### 启动服务器
```bash
# 基础搜索服务器
uv run mcp dev web_search.py

# 带历史记录的搜索服务器
uv run mcp dev web_search_his.py

# 替代搜索实现
uv run mcp dev web_search_alternative.py
```

#### 使用客户端
```bash
uv run python MCPClient.py
```

### 2. 文件操作服务器

#### 启动文件服务器
```bash
uv run mcp dev file_server.py
```

#### 使用文件客户端
```bash
uv run python file_client.py
```

### 3. 图像处理服务器

```bash
uv run mcp dev image_server.py
```

### 4. 资源管理服务器

```bash
uv run mcp dev resource_server.py
```

## 🔧 配置

### 环境变量

创建 `.env` 文件并添加以下配置：

```env
# OpenAI API配置
OPENAI_API_KEY=sk-***
OPENAI_BASE_URL=https://api.deepseek.com
OPENAI_MODEL=deepseek-chat

# 智谱AI配置
ZHIPU_API_KEY=your_zhipu_api_key

# 其他配置
DEBUG=true
```

### API密钥设置

1. **OpenAI API**: 用于MCP客户端
2. **智谱AI API**: 用于网络搜索功能

## 📖 API文档

### 网络搜索API

#### 请求格式
```json
{
  "query": "搜索查询内容"
}
```

#### 响应格式
```json
{
  "content": "搜索结果内容"
}
```

### 文件操作API

#### 读取文件
```json
{
  "path": "/path/to/file.txt"
}
```

#### 写入文件
```json
{
  "path": "/path/to/file.txt",
  "content": "文件内容"
}
```

## 🛠️ 开发

### 添加新的MCP服务器

1. 创建新的服务器文件
2. 继承 `FastMCP` 类
3. 使用 `@app.tool()` 装饰器定义工具
4. 实现工具逻辑

示例：
```python
from mcp.server import FastMCP

app = FastMCP('my-server')

@app.tool()
async def my_tool(param: str) -> str:
    """工具描述"""
    # 实现工具逻辑
    return "结果"
```

### 添加新的客户端

1. 创建客户端文件
2. 使用 `stdio_client` 连接服务器
3. 实现客户端逻辑

## 🐛 故障排除

### 常见问题

1. **API密钥错误**
   - 检查 `.env` 文件中的API密钥
   - 确保密钥有效且未过期

2. **网络连接问题**
   - 检查网络连接
   - 确认API端点可访问

3. **依赖安装问题**
   - 运行 `uv sync` 重新安装依赖
   - 检查Python版本兼容性

### 调试模式

启用调试模式：
```bash
DEBUG=true uv run mcp dev web_search.py
```

## 📝 更新日志

### v0.1.0
- 初始版本发布
- 实现基础MCP服务器
- 添加网络搜索功能
- 支持文件操作
- 添加图像处理功能

## 🤝 贡献

欢迎提交Issue和Pull Request！

### 贡献指南

1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🙏 致谢

- [Model Context Protocol](https://modelcontextprotocol.io/) - MCP协议
- [Hugging Face](https://huggingface.co/) - 模型和工具
- [智谱AI](https://open.bigmodel.cn/) - API服务

## 📞 联系方式

如有问题或建议，请通过以下方式联系：

- 提交Issue
- 发送邮件
- 项目讨论区

---

**注意**: 请确保在使用前正确配置API密钥，并遵守相关服务的使用条款。
