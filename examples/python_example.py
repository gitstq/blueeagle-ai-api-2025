"""
蓝鹰AI网关 (BlueEagle AI Gateway) - Python 调用示例
官方文档: https://ahg.codes
"""

from openai import OpenAI

# ==========================================
# 配置 | Configuration
# ==========================================
API_KEY = "YOUR_API_KEY"  # 替换为你的蓝鹰API密钥 | Replace with your BlueEagle API Key
BASE_URL = "https://ahg.codes/v1"

# ==========================================
# 初始化客户端 | Initialize Client
# ==========================================
client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)


def basic_chat():
    """基础对话示例 | Basic Chat Example"""
    print("=" * 50)
    print("基础对话 | Basic Chat")
    print("=" * 50)

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "用一句话介绍你自己。"}
        ],
        temperature=0.7,
        max_tokens=1000
    )

    print(f"回复 | Response: {response.choices[0].message.content}")
    print(f"消耗 | Usage: {response.usage}")
    print()


def multi_turn_chat():
    """多轮对话示例 | Multi-turn Conversation"""
    print("=" * 50)
    print("多轮对话 | Multi-turn Chat")
    print("=" * 50)

    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "我想学习Python编程。"},
        {"role": "assistant", "content": "太好了！Python是一门非常适合初学者的编程语言。你想从哪个方面开始学习？"},
        {"role": "user", "content": "请给我推荐3个学习Python的好方法。"}
    ]

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        temperature=0.7
    )

    print(f"回复 | Response: {response.choices[0].message.content}")
    print()


def streaming_chat():
    """流式输出示例 | Streaming Output Example"""
    print("=" * 50)
    print("流式输出 | Streaming Chat")
    print("=" * 50)

    stream = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "用中文写一首关于AI的短诗。"}
        ],
        stream=True,
        temperature=0.9
    )

    print("回复 | Response: ", end="", flush=True)
    for chunk in stream:
        if chunk.choices[0].delta.content is not None:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print("\n")


def claude_example():
    """Claude模型调用示例 | Claude Model Example"""
    print("=" * 50)
    print("Claude 对话 | Claude Chat")
    print("=" * 50)

    response = client.chat.completions.create(
        model="claude-3-5-sonnet-20241022",
        messages=[
            {"role": "user", "content": "What are the top 3 benefits of using an AI API gateway?"}
        ],
        max_tokens=1000
    )

    print(f"Claude 回复 | Claude Response: {response.choices[0].message.content}")
    print()


def gemini_example():
    """Gemini模型调用示例 | Gemini Model Example"""
    print("=" * 50)
    print("Gemini 对话 | Gemini Chat")
    print("=" * 50)

    response = client.chat.completions.create(
        model="gemini-2.5-pro",
        messages=[
            {"role": "user", "content": "Explain quantum computing in simple terms."}
        ],
        max_tokens=1000
    )

    print(f"Gemini 回复 | Gemini Response: {response.choices[0].message.content}")
    print()


if __name__ == "__main__":
    print("🦅 蓝鹰AI网关 Python 示例 | BlueEagle AI Gateway Python Examples")
    print(f"🌐 Base URL: {BASE_URL}")
    print(f"📖 文档 Docs: https://ahg.codes")
    print()

    try:
        basic_chat()
        multi_turn_chat()
        streaming_chat()
        claude_example()
        gemini_example()
        print("✅ 所有示例运行完成！| All examples completed!")
    except Exception as e:
        print(f"❌ 错误 Error: {e}")
        print("请检查：1) API Key是否正确 2) 网络是否通畅 3) 额度是否充足")
        print("Please check: 1) API Key 2) Network 3) Credits")
