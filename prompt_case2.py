from openai import OpenAI


client = OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

example_data = {
    "yes":[
        ("公司 A 今年盈利超 1889 万","A 公司今年财务报表营收稳步上升"),
        ("科技企业季度净利润大幅增长","科技企业最近季度的利润已经不断增加")
    ],
    "no":[
        ("公司 A 今年盈利超 1889 万","A 公司最近一次的财务报表显示其利润已经不断下降"),
        ("科技企业季度净利润大幅增长","科技企业最近一次的财务报表显示其利润已经不断下降")
    ]
}

questions = [
    ("沪深股市全天整体震荡上行","A 股大盘整日走势波动后小幅收涨"),
    ("科技股整体上行","科技股整日走势波动后小幅收涨"),
    ("基金散户入市数量创下年内新高","国债市场交易活跃度提升，中长期利率走低")
]

messages = [
    {"role": "system", "content": "你是一个专业的判断专家，能够判定文本的相似度"}
]

for key,value in example_data.items():
    for v in value:
        messages.append({"role": "user", "content": f"判断：{v[0]}和{v[1]}是否相似？"})
        messages.append({"role": "assistant", "content": key})

for q in questions:
    response = client.chat.completions.create(
        model="qwen3.5-flash",
        messages=messages + [{"role": "user", "content": f"判断：{q[0]}和{q[1]}是否相似？"}]
    )
    print(response.choices[0].message.content)