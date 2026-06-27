from langchain_core.prompts import PromptTemplate,FewShotPromptTemplate
from langchain_community.llms.tongyi import Tongyi

example_template = PromptTemplate.from_template("单词:{word},反义词:{antonym}")

#示例的动态数据注入，要求list内部嵌字典
examples_data = [
    {"word": "good", "antonym": "bad"},
    {"word": "tall", "antonym": "short"},
]
few_shot_template = FewShotPromptTemplate(
    example_prompt=example_template,       #示例数据模板
    examples=examples_data,                 #示例数据，用来注入动态数据的
    prefix="告诉我单词的反义词，我提供以下示例",         #前缀
    suffix="基于前面示例告知我{input_word}的反义词是：",         #后缀
    input_variables=['input_word']          #输入变量
)

prompt_text = few_shot_template.invoke(input={"input_word": "left"}).to_string()
print(prompt_text)

model = Tongyi()
#print(model.invoke(input=prompt_text))       '''23和24有什么区别'''
print(model.invoke(prompt_text))