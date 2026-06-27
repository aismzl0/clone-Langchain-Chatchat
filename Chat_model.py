"""from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.messages import SystemMessage, HumanMessage,AIMessage

#初始化模型
chat = ChatTongyi(model="qwen-turbo")

#准备消息list
messages = [
    SystemMessage(content="你是一个唐朝诗人"),
    HumanMessage(content="请写一首唐诗"),
    AIMessage(content='''哎呀，我这老夫虽不才，但略通诗文。让我为你吟一首吧.
*轻轻摇着扇子，踱步至案前*

《春日偶得》
风暖柳烟轻，花飞满径行。
闲来无事处，独坐听流莺。'''),
    HumanMessage(content="请再写一首唐诗"),

]

#流式输出
for chunk in chat.stream(messages):
    print(chunk.content, end="", flush=True)"""




#消息的简写形式
from langchain_community.chat_models.tongyi import ChatTongyi

model = ChatTongyi(model="qwen-turbo")

#准备消息列表
messages = [
    ("system","你是一个边塞诗人"),
    ("human","请写一首唐诗"),
    ("ai","锄禾日当午，汗滴禾下土。谁知盘中餐，粒粒皆辛苦。"),
    ("human","请再写一首唐诗")
]

#调用stream流式执行
res = model.invoke(input=messages)

#for循环迭代打印输出，通过.content属性获取输出
for chunk in res:
    print(chunk.content, end="", flush=True)