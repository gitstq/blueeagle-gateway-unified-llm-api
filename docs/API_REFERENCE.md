# BlueEagle AI Gateway - API Reference
# 蓝鹰AI网关 API 参考文档

## Base URL

```
https://ahg.codes/v1
```

## Authentication

All API requests require authentication via Bearer token:

```
Authorization: Bearer YOUR_BLUEEAGLE_API_KEY
```

Get your API Key at [https://ahg.codes](https://ahg.codes).

---

## Endpoints

### 1. Chat Completions

**POST** `/v1/chat/completions`

Create a chat completion with a supported model.

**Request Body:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `model` | string | Yes | Model ID (e.g., `gpt-4o`, `claude-3.5-sonnet`, `gemini-2.5-pro`) |
| `messages` | array | Yes | Array of message objects with `role` and `content` |
| `temperature` | float | No | Sampling temperature (0-2, default: 1) |
| `max_tokens` | integer | No | Maximum tokens to generate |
| `stream` | boolean | No | Enable streaming response (default: false) |
| `top_p` | float | No | Nucleus sampling parameter (0-1) |
| `stop` | string/array | No | Stop sequences |
| `presence_penalty` | float | No | Presence penalty (-2 to 2) |
| `frequency_penalty` | float | No | Frequency penalty (-2 to 2) |

**Message Object:**

```json
{
  "role": "system|assistant|user",
  "content": "message content"
}
```

**Response:**

```json
{
  "id": "chatcmpl-xxx",
  "object": "chat.completion",
  "created": 1234567890,
  "model": "gpt-4o",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "Hello! How can I help you?"
      },
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 10,
    "completion_tokens": 20,
    "total_tokens": 30
  }
}
```

---

### 2. Models

**GET** `/v1/models`

List all available models.

**Response:**

```json
{
  "object": "list",
  "data": [
    {
      "id": "gpt-4o",
      "object": "model",
      "owned_by": "openai"
    },
    {
      "id": "claude-3.5-sonnet",
      "object": "model",
      "owned_by": "anthropic"
    }
  ]
}
```

---

## Supported Models

| Model ID | Provider | Category |
|----------|----------|----------|
| `gpt-4o` | OpenAI | Flagship |
| `gpt-4o-mini` | OpenAI | Fast & Affordable |
| `gpt-4-turbo` | OpenAI | Legacy |
| `o1` | OpenAI | Reasoning |
| `o1-mini` | OpenAI | Reasoning (Fast) |
| `o3` | OpenAI | Reasoning |
| `o3-mini` | OpenAI | Reasoning (Fast) |
| `claude-3.5-sonnet` | Anthropic | Flagship |
| `claude-3.5-haiku` | Anthropic | Fast |
| `claude-3-opus` | Anthropic | Premium |
| `gemini-2.5-pro` | Google | Flagship |
| `gemini-2.5-flash` | Google | Fast |

---

## Error Handling

All errors follow the OpenAI error format:

```json
{
  "error": {
    "message": "Error description",
    "type": "error_type",
    "param": null,
    "code": "error_code"
  }
}
```

| HTTP Status | Error Type | Description |
|-------------|-----------|-------------|
| 401 | `authentication_error` | Invalid or missing API key |
| 404 | `not_found` | Model or endpoint not found |
| 429 | `rate_limit_error` | Rate limit exceeded |
| 500 | `server_error` | Internal server error |

---

## Rate Limits

Rate limits depend on your account tier. Visit [https://ahg.codes](https://ahg.codes) for details.

---

## SDK Compatibility

BlueEagle AI Gateway is 100% compatible with the official OpenAI SDK:

- **Python**: `pip install openai`
- **Node.js**: `npm install openai`
- **Java**: Official OpenAI Java SDK
- **Go**: Official OpenAI Go SDK

Simply change the `base_url` parameter to `https://ahg.codes/v1`.

---

## Support

- 🌐 Official Website: [https://ahg.codes](https://ahg.codes)
- 📧 Email: Via website contact form
- 💬 Live Chat: Available on website
