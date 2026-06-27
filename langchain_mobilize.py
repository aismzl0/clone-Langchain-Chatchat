#from langchain_community.chat_models import ChatTongyi
from langchain_community.llms.tongyi import Tongyi

model = Tongyi(model="qwen-turbo")

#调用invoke向模型提问
res = model.invoke(input="你是谁，能干啥")

print(res)