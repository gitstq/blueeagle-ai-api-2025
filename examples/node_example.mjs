// 蓝鹰AI网关 (BlueEagle AI Gateway) - Node.js 调用示例
// 官方文档: https://ahg.codes
// 官方网站: https://ahg.codes

import OpenAI from 'openai';

// ==========================================
// 配置 | Configuration
// ==========================================
const API_KEY = 'YOUR_API_KEY'; // 替换为你的蓝鹰API密钥 | Replace with your BlueEagle API Key
const BASE_URL = 'https://ahg.codes/v1';

// ==========================================
// 初始化客户端 | Initialize Client
// ==========================================
const client = new OpenAI({
  apiKey: API_KEY,
  baseURL: BASE_URL,
});

// ==========================================
// 基础对话 | Basic Chat
// ==========================================
async function basicChat() {
  console.log('='.repeat(50));
  console.log('基础对话 | Basic Chat');
  console.log('='.repeat(50));

  const response = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'system', content: 'You are a helpful assistant.' },
      { role: 'user', content: '用一句话介绍你自己。' },
    ],
    temperature: 0.7,
    max_tokens: 1000,
  });

  console.log(`回复 | Response: ${response.choices[0].message.content}`);
  console.log(`消耗 | Usage: ${JSON.stringify(response.usage)}`);
  console.log();
}

// ==========================================
// 流式输出 | Streaming Output
// ==========================================
async function streamingChat() {
  console.log('='.repeat(50));
  console.log('流式输出 | Streaming Chat');
  console.log('='.repeat(50));

  const stream = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'system', content: 'You are a helpful assistant.' },
      { role: 'user', content: '用中文写一首关于AI的短诗。' },
    ],
    stream: true,
    temperature: 0.9,
  });

  process.stdout.write('回复 | Response: ');
  for await (const chunk of stream) {
    const content = chunk.choices[0]?.delta?.content || '';
    process.stdout.write(content);
  }
  console.log('\n');
}

// ==========================================
// Claude 模型 | Claude Model
// ==========================================
async function claudeExample() {
  console.log('='.repeat(50));
  console.log('Claude 对话 | Claude Chat');
  console.log('='.repeat(50));

  const response = await client.chat.completions.create({
    model: 'claude-3-5-sonnet-20241022',
    messages: [
      {
        role: 'user',
        content: 'What are the top 3 benefits of using an AI API gateway?',
      },
    ],
    max_tokens: 1000,
  });

  console.log(`Claude 回复 | Claude Response: ${response.choices[0].message.content}`);
  console.log();
}

// ==========================================
// Gemini 模型 | Gemini Model
// ==========================================
async function geminiExample() {
  console.log('='.repeat(50));
  console.log('Gemini 对话 | Gemini Chat');
  console.log('='.repeat(50));

  const response = await client.chat.completions.create({
    model: 'gemini-2.5-pro',
    messages: [
      {
        role: 'user',
        content: 'Explain quantum computing in simple terms.',
      },
    ],
    max_tokens: 1000,
  });

  console.log(`Gemini 回复 | Gemini Response: ${response.choices[0].message.content}`);
  console.log();
}

// ==========================================
// 主函数 | Main
// ==========================================
async function main() {
  console.log('🦅 蓝鹰AI网关 Node.js 示例 | BlueEagle AI Gateway Node.js Examples');
  console.log(`🌐 Base URL: ${BASE_URL}`);
  console.log(`📖 文档 Docs: https://ahg.codes`);
  console.log();

  try {
    await basicChat();
    await streamingChat();
    await claudeExample();
    await geminiExample();
    console.log('✅ 所有示例运行完成！| All examples completed!');
  } catch (error) {
    console.error(`❌ 错误 Error: ${error.message}`);
    console.log('请检查：1) API Key是否正确 2) 网络是否通畅 3) 额度是否充足');
    console.log('Please check: 1) API Key 2) Network 3) Credits');
  }
}

main();
