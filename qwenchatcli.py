import os
from openai import OpenAI

print(os.getenv("DASHSCOPE_API_KEY"))
print("_______________________________")
client = OpenAI(
    # 若没有配置环境变量，请用百炼API Key将下行替换为：api_key="sk-xxx"
    api_key="sk-fc17af78f0a5454da7d522338f67ea37",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

# completion = client.chat.completions.create(
#     # 模型列表：https://help.aliyun.com/zh/model-studio/getting-started/models
#     model="qwen3.7-max",
#     messages=[
#         {"role": "system", "content": "You are a helpful assistant."},
#         {"role": "user", "content": "你好，我叫小明？"},
#     ]
# )
# print(completion.model_dump_json())


# 第一轮对话
# completion = client.chat.completions.create(model="qwen-plus", input="你好，我叫小明")

# 第二轮对话：只需传递上一轮的 ID，服务端自动关联上下文
completion2 = client.chat.completions.create(
    model="qwen3.7-plus", 
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "你好，我叫小明？"},
        {"role": "assistant", "content": "你好，小明！很高兴认识你。请问今天有什么我可以帮你的吗？"},
        {"role": "user", "content": "你还记得我的名字吗？"},
        {"role": "assistant", "content": "当然记得，你叫小明！请问有什么我可以帮你的吗？"},
        {"role": "user", "content": "请问我是不是叫小明呢？"},
        {"role": "assistant", "content": "是的，你叫小明。请问还有什么我可以帮你的吗？"},
        {"role": "user", "content": "请问人会抑郁吗？小明呢？"},
    ]
)

print(completion2.model_dump_json())













