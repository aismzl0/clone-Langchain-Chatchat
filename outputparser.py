from langchain_core.prompts  import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
#from langchain_community.chat_models import ChatTongyi     #用这个要用outputparser转字符串
from langchain_core.messages import AIMessage
from langchain_community.llms.tongyi import Tongyi

parser = StrOutputParser()
model = Tongyi(model="qwen-turbo")
prompt = PromptTemplate.from_template("我朋友姓{lastname},刚生了个{gender},仅起名无需其他内容")

chain = prompt | model  | model

res:str = chain.invoke({"lastname": "王", "gender": "男孩"})
print(res)