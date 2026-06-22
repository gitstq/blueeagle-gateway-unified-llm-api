/**
 * BlueEagle AI Gateway - Node.js Example
 * 蓝鹰AI网关 Node.js 调用示例
 *
 * Requirements:
 *     npm install openai
 *
 * Usage:
 *     node nodejs_example.js
 */

import OpenAI from 'openai';

// ============ 配置区域 ============
// 替换为您的蓝鹰AI网关 API Key
const API_KEY = 'YOUR_BLUEEAGLE_API_KEY';

// 蓝鹰AI网关 Base URL
const BASE_URL = 'https://ahg.codes/v1';
// ==================================

const client = new OpenAI({
  apiKey: API_KEY,
  baseURL: BASE_URL,
});

async function chatCompletionExample() {
  /** 普通对话补全示例 */
  const response = await client.chat.completions.create({
    model: 'gpt-4o', // 支持: gpt-4o, claude-3.5-sonnet, gemini-2.5-pro 等
    messages: [
      { role: 'system', content: '你是一个专业的AI助手。' },
      { role: 'user', content: '请用3句话介绍蓝鹰AI网关的核心优势。' },
    ],
    temperature: 0.7,
    max_tokens: 1000,
  });

  console.log('=== Chat Completion ===');
  console.log(`Model: ${response.model}`);
  console.log(`Response: ${response.choices[0].message.content}`);
  console.log(`Usage: Input=${response.usage.prompt_tokens}, Output=${response.usage.completion_tokens}, Total=${response.usage.total_tokens}`);
  console.log();
}

async function streamingExample() {
  /** 流式响应示例 */
  console.log('=== Streaming Response ===');
  const stream = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [{ role: 'user', content: '写一首关于人工智能的短诗。' }],
    stream: true,
    temperature: 0.8,
  });

  for await (const chunk of stream) {
    const content = chunk.choices[0]?.delta?.content;
    if (content) {
      process.stdout.write(content);
    }
  }
  console.log('\n');
}

async function multiModelExample() {
  /** 多模型切换示例 */
  const models = ['gpt-4o', 'claude-3.5-sonnet', 'gemini-2.5-flash'];
  const prompt = 'What is 2+2? Answer in one word.';

  console.log('=== Multi-Model Comparison ===');
  for (const model of models) {
    try {
      const response = await client.chat.completions.create({
        model,
        messages: [{ role: 'user', content: prompt }],
        max_tokens: 50,
      });
      console.log(`[${model}]: ${response.choices[0].message.content.trim()}`);
    } catch (e) {
      console.log(`[${model}]: Error - ${e.message}`);
    }
  }
  console.log();
}

async function listModelsExample() {
  /** 查询可用模型列表 */
  console.log('=== Available Models ===');
  const models = await client.models.list();
  for (let i = 0; i < Math.min(20, models.data.length); i++) {
    console.log(`  - ${models.data[i].id}`);
  }
  console.log(`  ... and more (total: ${models.data.length} models)`);
  console.log();
}

async function main() {
  console.log('🦅 BlueEagle AI Gateway - Node.js Examples');
  console.log('🌐 Official: https://ahg.codes\n');

  await chatCompletionExample();
  await streamingExample();
  await multiModelExample();
  await listModelsExample();
}

main().catch(console.error);
