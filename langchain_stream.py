from langchain_community.chat_models.tongyi import ChatTongyi

model = ChatTongyi(model="qwen-turbo")

res = model.stream(input="你是谁，能干啥")

for chunk in res:
    print(chunk,end="",flush=True)