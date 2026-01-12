import os
import time
from openai import OpenAI

# 请在此处填入你的 API Key
API_KEY = "sk-32f767fcbb91436e8141a70fa3dafad6"

def LLM_answer_stream_latency(question):
    """
    获取回答并测量首包延时 (Time to First Token, TTFT)
    """
    client = OpenAI(
        api_key=API_KEY,
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    )

    start_time = time.time() # 开始计时
    first_token_time = None
    full_response = ""
    
    try:
        # 开启 stream=True 以支持流式输出
        stream = client.chat.completions.create(
            model="qwen-flash",
            messages=[
                {'role': 'system', 'content': 'You are a helpful assistant.'},
                {'role': 'user', 'content': question}
            ],
            stream=True 
        )
        
        for chunk in stream:
            if first_token_time is None:
                # 记录首包到达时间
                first_token_time = time.time()
                # 仅记录时间，不打印，避免影响测试纯净度
            
            # 这里可以处理增量内容，但在测速中我们主要关注首包
            if chunk.choices[0].delta.content:
                full_response += chunk.choices[0].delta.content

        # 如果循环结束还没有首包时间（极罕见情况），设为结束时间
        if first_token_time is None:
            first_token_time = time.time()

        # 计算首包延时 (毫秒)
        latency_ms = (first_token_time - start_time) * 1000
        
    except Exception as e:
        print(f"发生错误: {e}")
        return 0, "" # 返回0延时和空字符串

    return latency_ms, full_response

if __name__ == "__main__":
    test_question = "上海明天天气怎么样"
    round_count = 10
    
    print(f"开始对 qwen-flash 进行 {round_count} 次测速...")
    print(f"测试问题: {test_question}")
    print("-" * 50)
    
    total_latency = 0
    latencies = []

    for i in range(round_count):
        latency, answer = LLM_answer_stream_latency(test_question)
        
        if latency > 0:
            latencies.append(latency)
            total_latency += latency
            print(f"第 {i+1} 次测试 - 首包延时: {latency:.2f} ms")
        else:
            print(f"第 {i+1} 次测试 - 失败")

    print("-" * 50)
    if latencies:
        avg_latency = total_latency / len(latencies)
        min_latency = min(latencies)
        max_latency = max(latencies)
        
        print(f"平均首包延时: {avg_latency:.2f} ms")
        print(f"最小首包延时: {min_latency:.2f} ms")
        print(f"最大首包延时: {max_latency:.2f} ms")
    else:
        print("所有测试均失败。")