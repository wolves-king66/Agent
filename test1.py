
from openai import OpenAI
#创建对象
client = OpenAI(
    #对象地址
    base_url="http://localhost:11434/v1"
)
#参数接收
response = client.chat.completions.create(
    model="qwen3-vl:4b",
    messages=[
        {"role": "system", "content": "你说Java专家 只能回答Java问题 其他问题不回答"},
        {"role": "user", "content": "怎么追一个女生"},
],
#流式输出
stream=True
)
#流式输出对应正确流式结果 二者缺一报错
# 正确方式：遍历流式响应
print("回复：", end="")
for chunk in response:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
        #流式输出以空格分隔——> end="" flush表示立刻刷新缓冲区
print()  # 最后换行