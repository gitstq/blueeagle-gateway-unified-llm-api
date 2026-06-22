"""
BlueEagle AI Gateway - Streaming Example
蓝鹰AI网关 流式响应示例

Requirements:
    pip install openai

Usage:
    python streaming_example.py
"""

from openai import OpenAI

# ============ 配置区域 ============
API_KEY = "YOUR_BLUEEAGLE_API_KEY"
BASE_URL = "https://ahg.codes/v1"
# ==================================


def basic_streaming():
    """基础流式响应"""
    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    print("=== Basic Streaming ===")
    stream = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": "用中文写一段关于AI未来的畅想，200字以内。"}],
        stream=True,
        temperature=0.8
    )

    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print("\n")


def stream_with_usage():
    """流式响应 + Token 用量统计"""
    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    print("=== Streaming with Usage Stats ===")
    stream = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": "Explain machine learning in simple terms."}],
        stream=True,
        stream_options={"include_usage": True}
    )

    collected_content = []
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            content = chunk.choices[0].delta.content
            collected_content.append(content)
            print(content, end="", flush=True)

        # 最后一个chunk包含usage信息
        if hasattr(chunk, 'usage') and chunk.usage:
            print(f"\n\n--- Usage ---")
            print(f"Input tokens:  {chunk.usage.prompt_tokens}")
            print(f"Output tokens: {chunk.usage.completion_tokens}")
            print(f"Total tokens:  {chunk.usage.total_tokens}")

            # 蓝鹰网关费用计算示例
            # GPT-4o: $2.50/1M input, $10/1M output, 0.09x倍率
            input_cost = chunk.usage.prompt_tokens / 1_000_000 * 2.50 * 0.09
            output_cost = chunk.usage.completion_tokens / 1_000_000 * 10.00 * 0.09
            total_cost = input_cost + output_cost
            print(f"\n--- Cost (BlueEagle 0.09x) ---")
            print(f"Input cost:   ${input_cost:.6f}")
            print(f"Output cost:  ${output_cost:.6f}")
            print(f"Total cost:   ${total_cost:.6f}")
            print(f"Official cost would be: ${total_cost / 0.09:.6f}")
            print(f"You saved: {(1 - 0.09) * 100:.0f}%")
    print()


def multi_turn_streaming():
    """多轮对话流式响应"""
    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    print("=== Multi-turn Streaming ===")
    messages = [
        {"role": "system", "content": "你是一个代码助手，回答简洁专业。"},
        {"role": "user", "content": "用Python写一个快速排序算法。"},
    ]

    # 第一轮
    stream = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        stream=True,
        temperature=0.3
    )
    assistant_response = []
    for chunk in stream:
        if chunk.choices[0].delta.content:
            content = chunk.choices[0].delta.content
            assistant_response.append(content)
            print(content, end="", flush=True)
    print("\n")

    # 第二轮 - 追加上下文
    messages.append({"role": "assistant", "content": "".join(assistant_response)})
    messages.append({"role": "user", "content": "这个算法的时间复杂度是多少？"})

    stream = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        stream=True,
        temperature=0.3
    )
    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print("\n")


if __name__ == "__main__":
    print("🦅 BlueEagle AI Gateway - Streaming Examples")
    print("🌐 Official: https://ahg.codes\n")

    basic_streaming()
    stream_with_usage()
    multi_turn_streaming()
