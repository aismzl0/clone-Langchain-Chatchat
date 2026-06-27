from openai import OpenAI
import json

client = OpenAI(
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)
schema =['日期','股票名称','开盘价','收盘价','成交量']
example_data = [
    {
        "content":"2022-02-10 新能源利好，新能源 A 股今日开盘价 158 人民币，一度下降至 142，随后回升至 155，最终以 161 人民币收盘，成交量达 28745",
        "answers":{
            "日期":"2022-02-10",
            "股票名称":"新能源",
            "开盘价":158,
            "收盘价":161,
            "成交量":28745
        }
    },
    {
        "content":"2022-02-11 贵州茅台 A 股今日开盘价 168 人民币，一度下降至 155，随后回升至 165，最终以 170 人民币收盘，成交量达 28745",
        "answers":{
            "日期":"2022-02-11",
            "股票名称":"贵州茅台",
            "开盘价":168,
            "收盘价":170,
            "成交量":28745
        }
    },
    {
        "content":"2022-03-05 医药政策利好，医药 A 股今日开盘价 96 人民币，一度下降至 83，随后回升至 91，最终以 98 人民币收盘，成交量达 19632",
        "answers":{
            "日期":"2022-03-05",
            "股票名称":"医药",
            "开盘价":96,
            "收盘价":98,
            "成交量":19632
        }
    }
]

quentions = [
    "2022-05-22 半导体国产替代利好，半导体 A 股今日开盘价 450 人民币，一度下降至 420，随后回升至 441，最终以 458 人民币收盘，成交量达 35671",
    "2022-06-30 基建投资利好，基建 A 股今日开盘价 78 人民币，一度下降至 71，随后回升至 76，最终以 80 人民币收盘，成交量达 22459"
]

messages = [
    {"role":"system",   "content":f"你帮我完成信息抽取，我给你句子，你抽取{schema}‘原文无信息回答’"}
]

for example in example_data:
    messages.append({"role":"user", "content":example["content"]})
    messages.append({"role":"assistant", "content":json.dumps(example["answers"],ensure_ascii=False)})

for q in quentions:
    response = client.chat.completions.create(
           model = "qwen3.5-flash",
           messages=messages + [{"role":"user", "content":f"按照上述示例抽取这个句子的信息：{q}"}]
    )
    print(response.choices[0].message.content)