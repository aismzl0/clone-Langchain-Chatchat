from openai import OpenAI

#获取client对象，openai类对象
client = OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

# 2. 调用模型
response = client.chat.completions.create(
    model="qwen3-max",
    messages=[
        {"role": "user", "content": "你是一个python编程专家，并且说话简洁明了不说废话"},
        {"role": "assistant", "content": "我非常了解python,并且回答简明扼要"},
        {"role": "user", "content": "输出1-10的偶数，使用python代码"},
    ]
)

#处理结果
print(response.choices[0].message.content)