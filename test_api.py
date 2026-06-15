import os
from openai import OpenAI

# 1. 初始化客户端
client = OpenAI(
    #api_key=os.environ.get("DEEPSEEK_API_KEY"),  # 从环境变量读取密钥  ,windows下执行cmd命令set DEEPSEEK_API_KEY=your-api-key-here，linux下export DEEPSEEK_API_KEY="your-api-key-here"
    api_key="sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", # 手动指定deepseek的apikey
    base_url="https://api.deepseek.com"         # DeepSeek API 地址
)

# 2. 发送请求
response = client.chat.completions.create(
    model="deepseek-v4-flash",  # 使用的模型名  deepseek-v4-flash或deepseek-v4-pro
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},  # 系统提示词
        {"role": "user", "content": "Hello!"}                          # 用户消息
    ],
    stream=False  # 非流式输出，一次返回完整结果
)

# 3. 打印回复内容
print(response.choices[0].message.content)