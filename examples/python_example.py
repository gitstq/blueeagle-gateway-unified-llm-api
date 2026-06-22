"""
BlueEagle AI Gateway - Python Example
蓝鹰AI网关 Python 调用示例

Requirements:
    pip install openai

Usage:
    python python_example.py
"""

from openai import OpenAI

# ============ 配置区域 ============
# 替换为您的蓝鹰AI网关 API Key
API_KEY = "YOUR_BLUEEAGLE_API_KEY"

# 蓝鹰AI网关 Base URL
BASE_URL = "https://ahg.codes/v1"
# ==================================


def chat_completion_example():
    """普通对话补全示例"""
    client = OpenAI(
        api_key=API_KEY,
        base_url=BASE_URL
    )

    response = client.chat.completions.create(
        model="gpt-4o",  # 支持: gpt-4o, claude-3.5-sonnet, gemini-2.5-pro 等
        messages=[
            {"role": "system", "content": "你是一个专业的AI助手。"},
            {"role": "user", "content": "请用3句话介绍蓝鹰AI网关的核心优势。"}
        ],
        temperature=0.7,
        max_tokens=1000
    )

    print("=== Chat Completion ===")
    print(f"Model: {response.model}")
    print(f"Response: {response.choices[0].message.content}")
    print(f"Usage: Input={response.usage.prompt_tokens}, Output={response.usage.completion_tokens}, Total={response.usage.total_tokens}")
    print()


def streaming_example():
    """流式响应示例"""
    client = OpenAI(
        api_key=API_KEY,
        base_url=BASE_URL
    )

    print("=== Streaming Response ===")
    stream = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "user", "content": "写一首关于人工智能的短诗。"}
        ],
        stream=True,
        temperature=0.8
    )

    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print("\n")


def multi_model_example():
    """多模型切换示例 - 展示蓝鹰网关的统一接入能力"""
    client = OpenAI(
        api_key=API_KEY,
        base_url=BASE_URL
    )

    models = ["gpt-4o", "claude-3.5-sonnet", "gemini-2.5-flash"]
    prompt = "What is 2+2? Answer in one word."

    print("=== Multi-Model Comparison ===")
    for model in models:
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=50
            )
            print(f"[{model}]: {response.choices[0].message.content.strip()}")
        except Exception as e:
            print(f"[{model}]: Error - {e}")
    print()


def list_models_example():
    """查询可用模型列表"""
    client = OpenAI(
        api_key=API_KEY,
        base_url=BASE_URL
    )

    print("=== Available Models ===")
    models = client.models.list()
    for model in models.data[:20]:  # 显示前20个模型
        print(f"  - {model.id}")
    print(f"  ... and more (total: {len(models.data)} models)")
    print()


if __name__ == "__main__":
    print("🦅 BlueEagle AI Gateway - Python Examples")
    print("🌐 Official: https://ahg.codes\n")

    # 运行示例
    chat_completion_example()
    streaming_example()
    multi_model_example()
    list_models_example()
