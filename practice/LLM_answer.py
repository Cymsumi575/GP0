import os
from openai import OpenAI

def LLM_answer(question):
    answer = " "
    try:
        client = OpenAI(
            api_key="sk-32f767fcbb91436e8141a70fa3dafad6",
            base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
        )

        completion = client.chat.completions.create(
            model="qwen-flash",
            messages=[
                {'role': 'system', 'content': 'You are a helpful assistant.'},
                {'role': 'user', 'content': question}
                ]
        )
        answer = completion.choices[0].message.content
    except Exception as e:
        print(f"错误信息：{e}")
    return answer

if __name__ == "__main__" :
    answer = LLM_answer('上海明天天气怎么样')
    print("回答：",answer)