'''from langchain_community.embeddings import DashScopeEmbeddings


model = DashScopeEmbeddings()

#字符串转向量
print(model.embed_query("我喜欢你"))
print(model.embed_documents(["我喜欢你","你喜欢我吗？","你喜欢谁"]))'''

from langchain_core.prompts import PromptTemplate
from langchain_community.chat_models import ChatTongyi

prompt_template = PromptTemplate.from_template(
    "我的邻居姓{lastname},刚生了{gender},你帮我这个邻居孩子起个名字，简单回答"
)

model = ChatTongyi(model="qwen-max")
#调用.format()方法注入信息
#prompt_text = prompt_template.format(lastname="王", gender="男")
#res = model.invoke(prompt_text)
#print(res)     '''18-21=23-25'''

chain = prompt_template | model
res = chain.invoke(input={"lastname": "王", "gender": "男"})
print(res)