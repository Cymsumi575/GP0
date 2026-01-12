# coding=utf-8

import dashscope
from dashscope.audio.tts_v2 import *

# 若没有将API Key配置到环境变量中，需将your-api-key替换为自己的API Key
dashscope.api_key = "sk-32f767fcbb91436e8141a70fa3dafad6"


def TTS(text,output_filename):
    # 不同模型版本需要使用对应版本的音色：
    model = "cosyvoice-v3-flash"
    voice = "longanyang"

    # 实例化SpeechSynthesizer，并在构造方法中传入模型（model）、音色（voice）等请求参数
    synthesizer = SpeechSynthesizer(model=model, voice=voice)
    audio = synthesizer.call(text)
    # 首次发送文本时需建立 WebSocket 连接，因此首包延迟会包含连接建立的耗时
    print('[Metric] requestId为: {}，首包延迟为: {}毫秒'.format(
        synthesizer.get_last_request_id(),
        synthesizer.get_first_package_delay()))

    # 将音频保存至本地
    with open(output_filename, 'wb') as f:
        f.write(audio)

if __name__ == "__main__" :
    TTS('今天天气真好啊','audio/tts_test1.mp3')