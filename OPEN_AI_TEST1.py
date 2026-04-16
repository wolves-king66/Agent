from openai import OpenAI
import os

# 初始化OpenAI客户端
# 配置连接到本地Ollama服务（而不是阿里云百炼）
client = OpenAI(
    # api_key=os.getenv("DASHSCOPE_API_KEY"),  # 注释掉：这是阿里云百炼的API Key
    # 基础URL：本地Ollama服务的端点（注意是http不是https）
    base_url="http://localhost:11434/v1"  # Ollama默认监听的地址和端口
)

# 定义对话消息列表
# messages是OpenAI API标准的对话格式
# role: 角色，可以是"user"(用户)、"assistant"(助手)、"system"(系统)
# content: 消息内容
messages = [{"role": "user", "content": "你是谁"}]

# 调用聊天补全接口
completion = client.chat.completions.create(
    model="qwen3-vl:4b",  # 模型名称：需要Ollama中已安装的模型
    # 注意：qwen3-vl:4b 这个模型名可能不存在
    # 常见模型：qwen2:7b, llama3.2, mistral等
    messages=messages,  # 传入对话消息列表
    # extra_body={"enable_thinking": True},  # 注释掉原因：
    # 1. 这是阿里云百炼特有的参数
    # 2. 本地Ollama并不支持深度思考功能
    # 3. 开启后也不会输出reasoning_content
    stream=True  # 启用流式输出
    # True: 逐字/逐块返回内容（像打字机效果）
    # False: 等待全部生成后一次性返回
)

# 遍历流式响应的每个数据块
# completion是一个生成器（Generator），每次yield一个chunk
for chunk in completion:
    # chunk.choices[0] - 第一个（也是唯一的）回复选项
    # .delta - 流式响应的增量数据块
    # .content - 本次返回的文本内容片段
    # end="" - print函数不换行（因为流式输出要连续显示）
    # flush=True - 立即刷新输出缓冲区，强制实时显示（不等待缓冲区满）
    print(chunk.choices[0].delta.content, end="", flush=True)

# 代码执行流程说明：
# 1. 发送请求到Ollama服务
# 2. Ollama开始生成回复
# 3. 每生成一小段文本，就立即返回一个chunk
# 4. 循环中的print立即显示这个文本片段
# 5. 用户看到的效果是文字逐字/逐块出现
# 6. 所有chunk处理完成后，程序结束

# 潜在问题和改进建议：
# 问题1: chunk.choices[0].delta.content 可能为None（最后一块）
# 改进: 添加判断避免打印None
#
# 问题2: 模型名"qwen3-vl:4b"可能不存在
# 解决: 运行 'ollama list' 查看已安装模型
#
# 问题3: 没有错误处理
# 改进: 添加try-except捕获网络错误、模型不存在等异常