import os
from openai import OpenAI

import asyncio

async def LLM_answer_stream(question):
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
            ],
            stream=True
        )  
        for chunk in completion:
            content = chunk.choices[0].delta.content
            if content is not None:
                await asyncio.sleep(0) 
                yield content
        print()
    except Exception as e:
        print(f"错误信息：{e}")

async def main():
    question = '上海明天天气怎么样'
    print("开始接收流式回答：")
    async for i in LLM_answer_stream(question):
        print("回答片段：", i)

if __name__ == "__main__":
    asyncio.run(main())