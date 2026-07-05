<div align="center">

# 🦅 蓝鹰AI网关 | BlueEagle AI Gateway

### 🌍 全球顶尖大模型统一API网关 — 一站式接入所有主流AI模型

**Global Leading LLM Unified API Gateway — Access All Major AI Models in One Place**

⚡ **0.09x 官方倍率** | 💰 **1:1 充值比例** | 🔒 **100% 原生官方号池** | 🔄 **零代码迁移**

[立即使用 Visit Now](https://ahg.codes) · [获取API密钥 Get API Key](https://ahg.codes) · [查看文档 Docs](https://ahg.codes)

</div>

---

## 📌 项目简介 | About

**蓝鹰AI网关（BlueEagle AI Gateway）** 是一个面向全球开发者的高品质AI大模型API中转服务。我们聚合了 OpenAI、Anthropic Claude、Google Gemini 等全球顶尖大模型，通过统一兼容OpenAI接口规范的API，让开发者用一个接口、一个密钥，即可调用所有主流AI模型。

**BlueEagle AI Gateway** is a premium API proxy service for global AI developers. We aggregate world-leading LLMs including OpenAI, Anthropic Claude, Google Gemini, and more — delivered through a single unified API that's 100% compatible with the OpenAI interface specification.

### 🎯 为什么选择蓝鹰？| Why BlueEagle?

| 优势 | 蓝鹰AI网关 | 其他中转站 |
|------|-----------|-----------|
| 💰 价格倍率 | **0.09x**（仅为官方9%） | 0.3x ~ 1.0x |
| 💵 充值比例 | **1:1**（1元=1美元） | 1:5 ~ 1:15 |
| 🔒 号池质量 | **100%原生官方号池** | 共享/混合/二次中转 |
| ⏱ 额度有效期 | **永久有效，不清零** | 有过期时间 |
| 🔄 负载均衡 | 多账号智能负载 + 毫秒级故障切换 | 单节点/无切换 |
| 🧑‍💻 接口规范 | **完全兼容 OpenAI API** | 自定义/部分兼容 |
| 🎁 免费测试 | **注册即送测试额度** | 通常无 |
| 📊 计费方式 | 按量计费，用多少付多少 | 套餐制/最低消费 |

---

## ✨ 核心优势 | Core Advantages

### 💰 极致性价比 — 0.09x 超低倍率

消耗倍率仅为官方定价的 **9%**，这意味着你花同样的钱可以获得 **11倍以上** 的API调用量。

> **示例**：GPT-4o 官方价格 $5/1M tokens → 蓝鹰价格仅 **$0.45/1M tokens**
> 
> **Example**: GPT-4o official price $5/1M tokens → BlueEagle only **$0.45/1M tokens**

### 💵 1:1 充值比例

充 **1元人民币** = **1美元官方额度**，无汇率加价、无隐藏手续费。

> **示例**：充值 10元人民币 → 获得 10美元API额度
> 
> **Example**: Deposit ¥10 RMB → Get $10 API credit

### 🔒 100% 原生官方号池

- ✅ 无掺假、无共享、无二次中转
- ✅ 所有API请求直达官方服务器
- ✅ 保证响应质量和速度与官方一致
- ✅ No adulteration, no shared pools, no secondary proxying
- ✅ All API requests go directly to official servers

### 🎁 注册即送测试额度

注册账号即可获得免费测试额度，零成本体验所有模型。零风险，零门槛。

Sign up and get free test credits to experience all models at zero cost.

---

## 📋 支持模型列表 | Supported Models

| 模型提供商 | 模型列表 | 状态 |
|-----------|---------|------|
| **OpenAI** | GPT-4o, GPT-4o-mini, GPT-4-Turbo, GPT-3.5-Turbo, o1, o1-mini, o3-mini | ✅ 已支持 |
| **Anthropic Claude** | Claude 4 Opus, Claude 4 Sonnet, Claude 3.5 Sonnet, Claude 3 Opus, Claude 3 Haiku | ✅ 已支持 |
| **Google Gemini** | Gemini 2.5 Pro, Gemini 2.5 Flash, Gemini 2.0 Flash, Gemini 1.5 Pro | ✅ 已支持 |
| **Antigravity** | Antigravity 全系列 | ✅ 已支持 |
| **DeepSeek** | DeepSeek V3, DeepSeek-R1 | 🔜 即将支持 |
| **通义千问 Qwen** | Qwen-Max, Qwen-Plus | 🔜 即将支持 |
| **Meta Llama** | Llama 3.1, Llama 3 | 🔜 即将支持 |

> 💡 持续更新中，更多模型即将上线！持续关注 [https://ahg.codes](https://ahg.codes)
>
> 💡 More models coming soon! Stay tuned at [https://ahg.codes](https://ahg.codes)

---

## 🚀 快速开始 | Quick Start

使用蓝鹰AI网关非常简单，只需将 `base_url` 替换为蓝鹰地址，其他代码无需任何修改。

Using BlueEagle is simple — just replace `base_url` with our endpoint. No other code changes needed.

### Step 1: 获取API密钥 | Get Your API Key

访问 [https://ahg.codes](https://ahg.codes) 注册账号并获取你的 API Key。

Visit [https://ahg.codes](https://ahg.codes) to sign up and get your API Key.

### Step 2: 发起调用 | Make API Calls

#### 🖥️ cURL 示例

```bash
curl https://ahg.codes/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {
        "role": "user",
        "content": "Hello! 你好！"
      }
    ],
    "temperature": 0.7
  }'
```

#### 🐍 Python 示例

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://ahg.codes/v1"
)

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hello! 你好！"}
    ],
    temperature=0.7
)

print(response.choices[0].message.content)
```

#### 🟢 Node.js 示例

```javascript
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: 'YOUR_API_KEY',
  baseURL: 'https://ahg.codes/v1'
});

const response = await client.chat.completions.create({
  model: 'gpt-4o',
  messages: [
    { role: 'system', content: 'You are a helpful assistant.' },
    { role: 'user', content: 'Hello! 你好！' }
  ],
  temperature: 0.7
});

console.log(response.choices[0].message.content);
```

### 更多示例 | More Examples

查看 [`examples/`](./examples) 目录获取完整示例代码，包括流式输出、多轮对话、图片理解等。

Check the [`examples/`](./examples) directory for full code samples including streaming output, multi-turn conversations, and vision capabilities.

---

## 💰 充值与计费说明 | Pricing & Billing

### 计费方式 | Billing Method

- **按量计费**：用多少付多少，无最低消费、无套餐绑定
- **额度永久有效**：充值的额度永远不会过期、不会清零
- **实时扣费**：每次API调用实时扣除对应额度
- **透明定价**：所有模型定价公开透明，可在控制台查看

### 💡 费用示例 | Cost Example

以 **GPT-4o** 为例：

| 使用量 | 官方费用 | 蓝鹰费用 | 节省 |
|--------|---------|---------|------|
| 1M input tokens | $2.50 | **$0.225** | 🟢 91% |
| 1M output tokens | $10.00 | **$0.90** | 🟢 91% |
| 10M tokens (混合) | ~$45.00 | **~$4.05** | 🟢 91% |

> 💡 以上费用基于 **1:1 充值比例**（充1元=1美元）和 **0.09x 消耗倍率** 计算

### 🔁 零代码迁移 | Zero-Code Migration

如果你已经在使用 OpenAI SDK，只需修改一行代码：

```python
# 原来的代码
# client = OpenAI(api_key="sk-xxx")

# 修改为
client = OpenAI(api_key="YOUR_BLUEEAGLE_KEY", base_url="https://ahg.codes/v1")
```

就这些！其他所有代码完全不需要改动。

That's it! No other code changes required.

---

## ⚔️ 竞品对比 | Competitive Comparison

| 特性 Feature | 蓝鹰AI网关<br>BlueEagle | 中转站A<br>Relay A | 中转站B<br>Relay B | 官方直连<br>Official |
|-------------|:---------:|:---------:|:---------:|:---------:|
| 价格倍率 Price | **0.09x** | 0.5x | 0.3x | 1.0x |
| 充值比例 Rate | **1:1** | 1:7 | 1:5 | - |
| 号池质量 Pool | **100%官方** | 混合 | 共享 | 官方 |
| 支持模型数 Models | **10+** | 5 | 8 | 各自 |
| 故障切换 Failover | **毫秒级** | 分钟级 | 无 | N/A |
| 额度有效期 Validity | **永久** | 30天 | 90天 | 按月计费 |
| 免费测试 Free Trial | **✅** | ❌ | ❌ | ✅ |
| OpenAI兼容 Compat | **100%** | 80% | 90% | 100% |

---

## 🏗️ 高可用架构 | High Availability Architecture

```
                        ┌─────────────────┐
                        │   蓝鹰AI网关      │
                        │ BlueEagle GW    │
                        │  (Smart LB)     │
                        └────────┬────────┘
                                 │
              ┌──────────────────┼──────────────────┐
              │                  │                   │
     ┌────────▼────────┐ ┌──────▼───────┐ ┌────────▼────────┐
     │  OpenAI Pool    │ │ Claude Pool  │ │  Gemini Pool    │
     │  100% Official  │ │ 100% Official│ │ 100% Official   │
     │  Auto Failover │ │ Auto Failover│ │ Auto Failover   │
     └────────────────┘ └──────────────┘ └─────────────────┘
```

- **多账号智能负载均衡**：多账号池动态分配请求，避免单账号限流
- **毫秒级故障切换**：检测到异常请求自动切换至健康节点
- **全链路加密**：所有通信使用 TLS 1.3 加密
- **Multi-account intelligent load balancing**: Dynamic request distribution across account pools
- **Millisecond-level failover**: Auto-switch to healthy nodes on anomaly detection
- **End-to-end encryption**: All communications secured with TLS 1.3

---

## 📞 联系与支持 | Contact & Support

- 🌐 官网 Website: [https://ahg.codes](https://ahg.codes)
- 📧 邮箱 Email: support@ahg.codes
- 💬 在线客服 Live Chat: 通过官网在线咨询

遇到任何问题，欢迎随时联系我们！
Feel free to reach out for any questions!

---

## 🤝 贡献 | Contributing

欢迎提交 Issue 和 Pull Request 来帮助改进这个项目。
Issues and Pull Requests are welcome!

---

## ⚠️ 免责声明 | Disclaimer

本仓库仅用于展示和推广蓝鹰AI网关服务（https://ahg.codes）的使用方法与优势。所有API服务由蓝鹰AI网关独立运营，与OpenAI、Anthropic、Google等模型提供商无直接关联。使用本服务时，请遵守相关AI模型的使用条款和当地法律法规。

This repository is for demonstrating and promoting the BlueEagle AI Gateway service (https://ahg.codes). All API services are independently operated by BlueEagle AI Gateway and are not directly affiliated with OpenAI, Anthropic, Google, or other model providers. Please comply with the terms of service of relevant AI models and local laws and regulations when using this service.

---

<div align="center">

**⭐ 如果这个项目对你有帮助，请给一个 Star！**

**If this project helps you, please give it a Star! ⭐**

[🦅 立即使用蓝鹰AI网关 | Start Using BlueEagle Now](https://ahg.codes)

</div>
