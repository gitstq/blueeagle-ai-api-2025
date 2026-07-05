#!/bin/bash
# ============================================
# 蓝鹰AI网关 (BlueEagle AI Gateway) - Shell/cURL 调用示例
# 官方网站: https://ahg.codes
# ============================================

# 配置 | Configuration
API_KEY="YOUR_API_KEY"  # 替换为你的蓝鹰API密钥
BASE_URL="https://ahg.codes/v1"

echo "🦅 蓝鹰AI网关 cURL 示例 | BlueEagle AI Gateway cURL Examples"
echo "🌐 Base URL: $BASE_URL"
echo "📖 文档 Docs: https://ahg.codes"
echo ""

# ==========================================
# 1. GPT-4o 基础对话 | Basic Chat
# ==========================================
echo "=========================================="
echo "1. GPT-4o 基础对话 | Basic Chat"
echo "=========================================="

curl -s "$BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "Hello! 用一句话介绍你自己。"}
    ],
    "temperature": 0.7,
    "max_tokens": 500
  }' | python3 -m json.tool 2>/dev/null || echo "请安装 python3 以格式化输出 | Install python3 for formatted output"

echo ""
echo ""

# ==========================================
# 2. Claude 3.5 Sonnet 对话 | Claude Chat
# ==========================================
echo "=========================================="
echo "2. Claude 3.5 Sonnet 对话 | Claude Chat"
echo "=========================================="

curl -s "$BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -d '{
    "model": "claude-3-5-sonnet-20241022",
    "messages": [
      {"role": "user", "content": "What is the future of AI?"}
    ],
    "max_tokens": 500
  }' | python3 -m json.tool 2>/dev/null || echo "Raw output above"

echo ""
echo ""

# ==========================================
# 3. Gemini 2.5 Pro 对话 | Gemini Chat
# ==========================================
echo "=========================================="
echo "3. Gemini 2.5 Pro 对话 | Gemini Chat"
echo "=========================================="

curl -s "$BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -d '{
    "model": "gemini-2.5-pro",
    "messages": [
      {"role": "user", "content": "Explain machine learning in one paragraph."}
    ],
    "max_tokens": 500
  }' | python3 -m json.tool 2>/dev/null || echo "Raw output above"

echo ""
echo ""

# ==========================================
# 4. 流式输出 | Streaming Output
# ==========================================
echo "=========================================="
echo "4. GPT-4o 流式输出 | Streaming Output"
echo "=========================================="

curl -s "$BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -N \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "Say hello in 5 languages."}
    ],
    "stream": true,
    "max_tokens": 200
  }'

echo ""
echo ""
echo "✅ 所有示例完成！| All examples completed!"
