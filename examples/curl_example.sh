#!/bin/bash
# ============================================================
# BlueEagle AI Gateway - cURL Example
# 蓝鹰AI网关 cURL 调用示例
#
# Usage:
#     chmod +x curl_example.sh
#     ./curl_example.sh
# ============================================================

# ============ 配置区域 ============
# 替换为您的蓝鹰AI网关 API Key
API_KEY="YOUR_BLUEEAGLE_API_KEY"

# 蓝鹰AI网关 Base URL
BASE_URL="https://ahg.codes/v1"
# ==================================

echo "🦅 BlueEagle AI Gateway - cURL Examples"
echo "🌐 Official: https://ahg.codes"
echo ""

# --------------------------------------------------
# 1. 普通对话补全 | Chat Completion
# --------------------------------------------------
echo "=== 1. Chat Completion (GPT-4o) ==="
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "What is BlueEagle AI Gateway in one sentence?"}
    ],
    "temperature": 0.7,
    "max_tokens": 200
  }' | python3 -m json.tool 2>/dev/null || echo "Response received (install python3 for pretty print)"
echo ""

# --------------------------------------------------
# 2. Claude 模型调用 | Claude Model
# --------------------------------------------------
echo "=== 2. Chat Completion (Claude 3.5 Sonnet) ==="
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "claude-3.5-sonnet",
    "messages": [
      {"role": "user", "content": "Explain quantum computing in 3 simple sentences."}
    ],
    "max_tokens": 200
  }' | python3 -m json.tool 2>/dev/null || echo "Response received"
echo ""

# --------------------------------------------------
# 3. Gemini 模型调用 | Gemini Model
# --------------------------------------------------
echo "=== 3. Chat Completion (Gemini 2.5 Flash) ==="
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gemini-2.5-flash",
    "messages": [
      {"role": "user", "content": "What is the speed of light?"}
    ],
    "max_tokens": 100
  }' | python3 -m json.tool 2>/dev/null || echo "Response received"
echo ""

# --------------------------------------------------
# 4. 流式响应 | Streaming Response
# --------------------------------------------------
echo "=== 4. Streaming Response ==="
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "Count from 1 to 5, one number per line."}
    ],
    "stream": true
  }'
echo ""
echo ""

# --------------------------------------------------
# 5. 查询可用模型列表 | List Models
# --------------------------------------------------
echo "=== 5. List Available Models ==="
curl -s "${BASE_URL}/models" \
  -H "Authorization: Bearer ${API_KEY}" | python3 -m json.tool 2>/dev/null || echo "Response received"
echo ""

echo "✅ All examples completed!"
echo "🌐 Get your API Key at: https://ahg.codes"
