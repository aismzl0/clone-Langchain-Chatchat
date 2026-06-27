from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_community.chat_models import ChatTongyi

str_parser = StrOutputParser()
json_parser = JsonOutputParser()

model = ChatTongyi(model="qwen-turbo",streaming=True)

first_prompt = PromptTemplate.from_template(
    "我朋友姓{lastname},刚生了{gender},请起名,并封装到json格式返回给我"
    "要求key是name,value是起的名字。请严格遵守格式要求"
)

second_prompt = PromptTemplate.from_template(
    "解析姓名{name}的含义"
)

chain = first_prompt | model | json_parser | second_prompt | model | str_parser

for chunk in chain.stream({"lastname": "王", "gender": "男"}):  # 输入参数
    print(chunk,end='',flush=True)