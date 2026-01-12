import os
from openai import OpenAI

def LLM_answer(question):
    answer = " "
    try:
        client = OpenAI(
            # 若没有配置环境变量，请用阿里云百炼API Key将下行替换为: api_key="sk-xxx",
            # 新加坡和北京地域的API Key不同。获取API Key: https://help.aliyun.com/zh/model-studio/get-api-key
            api_key="sk-32f767fcbb91436e8141a70fa3dafad6",
            # 以下是北京地域base_url，如果使用新加坡地域的模型，需要将base_url替换为: https://dashscope-intl.aliyuncs.com/compatible-mode/v1
            base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
        )

        completion = client.chat.completions.create(
            model="qwen-flash", # 模型列表: https://help.aliyun.com/zh/model-studio/getting-started/models
            messages=[
                {'role': 'system', 'content': 'You are a helpful assistant.'},
                {'role': 'user', 'content': question}
                ]
        )
        print(completion.choices[0].message.content)
        answer = completion.choices[0].message.content
    except Exception as e:
        print(f"错误信息：{e}")
    return answer

if __name__ == "__main__" :
    answer = LLM_answer('上海明天天气怎么样')
    print("回答：",answer)