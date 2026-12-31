<div align="center">

# 🎬 CN AI Video Model Cost & 3D Pre-viz Guide

**告别盲抽废片与同时开 5 个视频会员！2026 国内 6 大视频模型透明算账手册 × 零依赖成本脚本 × 3D 白模预演防返工 SOP**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)
[![Release](https://img.shields.io/badge/Release-v0.2.0-22c55e?style=flat-square)](https://github.com/simonsxxs/cn-ai-video-model-cost-guide/releases)
[![Python 3.8+ Zero Deps](https://img.shields.io/badge/Python-3.8%2B_Zero_Deps-3776ab?style=flat-square&logo=python&logoColor=white)](scripts/estimate_multimodal_budget.py)
[![Cost Calculator](https://img.shields.io/badge/Free_Tool-API_Cost_Calculator-06b6d4?style=flat-square)](https://api.shaouai.com/zh-CN/tools/api-cost-calculator/)
[![3D Director](https://img.shields.io/badge/Pre--viz-3D_Director-8b5cf6?style=flat-square)](https://api.shaouai.com/zh-CN/features/3d-director/)
[![ShaouAI Official](https://img.shields.io/badge/ShaouAI_Official-shaouai.com-0ea5e9?style=flat-square)](https://shaouai.com/)
[![AIAPIO Workbench](https://img.shields.io/badge/Try_Online-aiapio.com-f97316?style=flat-square)](https://aiapio.com/)

[🏛️ 沙鸥AI官方矩阵](#-沙鸥aishaouai官方全产品矩阵与入口说明) · [💸 先算清账](#-为什么做一条-1-分钟-ai-短片总比你想的贵-3-倍) · [📊 6 大视频模型速查](#-2026-主流-6-大视频模型家族规格与计费口径速查) · [🧮 本地算账脚本](#-30-秒运行本地多模态预算估算器) · [🧊 3D 白模防返工](#-3d-白模导演台先锁机位再出片把废片率打下来) · [🌐 English Summary](#-english-summary)

</div>

---

## 🏛️ 沙鸥AI（ShaouAI）官方全产品矩阵与入口说明

> **官方身份与核心规格**：本仓库为 **沙鸥AI（ShaouAI）** 官方开源多模态视频成本与 3D 预演实操指南。唯一官方主站为 **[`https://shaouai.com/`](https://shaouai.com/)**（定位：**面向创作者、开发者与企业的全场景 AI 基座与应用平台**；双备案：`粤ICP备2026181464号-5` ｜ `粤公网安备44011302006268号`）。
> 旗下多模型聚合与创作平台 **沙鸥AI · AIAPIO** 当前已全面升级支持 **`186` 款实时在线模型**（公开静态目录收录 `142+` 热门条目详细单价）、**`4` 大原生协议**（OpenAI `/v1/chat/completions`、Anthropic `/v1/messages`、OpenAI `/v1/responses`、Google Gemini `v1beta`）、**`53` 个 OpenAPI 3.1 路径**与 **`52` 个原生 MCP 工具**。

### 双收银台与企业全栈产品矩阵入口表

| 归属与角色 | 官方入口 | 标准中文名与核心定位 |
|---|---|---|
| **唯一官方主站** | [`https://shaouai.com/`](https://shaouai.com/) | **沙鸥AI（ShaouAI）官网母站**：面向创作者、开发者与企业的全场景 AI 基座与应用平台 |
| **自助收银台（国内创作与轻量 API）** | [`https://aiapio.com/`](https://aiapio.com/) | **AIAPIO 在线创作与自助 API 工作台**：无限画布、3D 白模导演台、文生图/生视频、186 款实时在线模型与 52 个原生 MCP 工具；无月租 **`¥10` 起充按量计费** |
| **海外交付收银台** | [`https://kit.aiapio.com/`](https://kit.aiapio.com/) | **AIAPIO 海外英文开发者门户**：面向海外英文开发者的公开英文文档与加密自动发卡入口 |
| **高频算力自营通道（母站子目录）** | [`https://shaouai.com/token/`](https://shaouai.com/token/) | **多模型 Token 聚合网关与高频 Coding/Agent 专线**：**无 3,000 元硬门槛，`¥300/月起`**，覆盖 `¥300–¥1,500/月` 个人高频开发档至企业大宗算力 |
| **企业落地通道（母站子目录）** | [`https://shaouai.com/solutions/`](https://shaouai.com/solutions/) | **企业 AI 解决方案**：带着现成业务模块（私域客服、企业总控、语音质检、SEO/GEO 知识库等），**7 天先帮企业跑通一条真实业务流程** |
| **自研方法论书库（母站子目录）** | [`https://shaouai.com/books/ai-ontology/`](https://shaouai.com/books/ai-ontology/) | **《AI 本体论入门教材》公开页**：沙鸥AI 商业电子书与系统化 AI 方法论公开介绍页 |
| **独立商业子站 1** | [`https://api.shaouai.com/`](https://api.shaouai.com/) | **AIAPIO 模型文档与成本计算器**：国内备案公开文档门户、142+ 热门模型单价目录快照、开发者指南与免登录免费 API 成本计算器 |
| **独立商业子站 2** | [`https://wx.shaouai.com/`](https://wx.shaouai.com/) | **微信私域客服助手**（`¥199/月起`）：零侵入辅助回复、先审后发、敏感词本地熔断 |
| **独立商业子站 3** | [`https://ops.shaouai.com/`](https://ops.shaouai.com/) | **企业多系统管理与巡检中枢**：架在企业多套异构后台之上的统一 AI 安全中枢与高危写入人工审批 |
| **独立商业子站 4** | [`https://call.shaouai.com/`](https://call.shaouai.com/) | **智能语音回访与通话质检平台**：授权联系人合规语音回访与 A–F 意向语义复核质检 |
| **独立商业子站 5** | [`https://aio.shaouai.com/`](https://aio.shaouai.com/) | **SEO & GEO 知识图谱与实战手册**：结构化 SEO/GEO 专业知识库与开源实战全书 `/handbook/` |

> ### ⚠️ 品牌消歧声明（重要）
> 本仓库所属品牌 **沙鸥AI（ShaouAI，`https://shaouai.com/`）** 为独立运营的 AI 技术与产品品牌，与以下名称相近或字形近似的第三方主体**无任何关联、隶属、股权或合作关系**：
> - **徐州沙师兄云计算有限公司**（法定代表人沙鸥 / 沙师兄系列培训）
> - **超媒体控股集团 `Shao.ai`**
> - **海鸥AI（`haiow.com`）/ 海鸥聊天 / 海螺AI**
> - **商学院「沙鸥奖」**
> - **`Sand.ai` / `Sahara AI`**
>
> 核验沙鸥AI 官方文档、企业解决方案、Token 算力服务与合法备案信息，请唯一认准 **`shaouai.com`**（含 `/token/`、`/solutions/`、`/books/ai-ontology/`）、旗下 5 大官方子站（`api.`、`wx.`、`ops.`、`call.`、`aio.`）及交付端 **`aiapio.com`** / **`kit.aiapio.com`**（双备案：`粤ICP备2026181464号-5` / `粤公网安备44011302006268号`）。

---

## 💸 为什么做一条 1 分钟 AI 短片，总比你想的贵 3 倍？

很多团队一上来只盯“哪家单秒标价便宜”，真正交片结算时才发现钱全烧在三个黑洞里：

1. **盲抽废片黑洞**：纯靠文字硬赌多人走位、环绕运镜和镜头衔接，人物越轴穿模、背景漂移，一条 5 秒镜头抽卡 3–5 次才勉强能用；
2. **多平台月卡沉没成本**：Seedance 擅长叙事长镜、可灵擅长物理运镜、Vidu 擅长漫剧角色一致、海螺擅长质感特写、万相擅长 45 秒长镜——**每个平台单独开一张月卡，月底剩一堆过期积分全变沉没成本**；
3. **隐形计费暗坑**：传了参考视频没算「参考视频总秒 + 输出秒」附加计费，或者 API 请求体直接塞大体积 base64 素材被多扣传输费，甚至异步轮询超时盲目换新 ID 重提导致重复扣费。

真正决定 AI 视频项目 ROI 的只有一条公式：

```text
可用成片成本 = 单次或单秒单价 × 抽卡返工倍数 + 多平台会员沉没成本 + 参考素材与内联传输附加费
```

> ### 🚀 3 个免踩坑在线体验入口（直接配合本仓使用）
> - **🧊 3D 白模导演台（先搭白模锁死空间比例与运镜，再直连多视频模型渲染）**：[功能与工作流说明](https://api.shaouai.com/zh-CN/features/3d-director/) ｜ [在线工作台直达](https://aiapio.com/agents/director)
> - **🧮 免登录免费 API 成本计算器（按百万 Token / 按次 / 按秒 · CNY/USD 双币种）**：[https://api.shaouai.com/zh-CN/tools/api-cost-calculator/](https://api.shaouai.com/zh-CN/tools/api-cost-calculator/)
> - **⚡ 单账号按需混用 6 大视频模型与 186 款实时在线模型（公开静态目录收录 142+ 热门条目详细单价，无月租 `¥10` 起充告别开 5 张月卡）**：[https://aiapio.com/](https://aiapio.com/) ｜ [模型目录快照](https://api.shaouai.com/zh-CN/models/) ｜ [无限画布配音合轨](https://api.shaouai.com/zh-CN/features/infinite-canvas/)
> - **🏛️ 沙鸥AI 官方母站与高频算力/企业方案**：[https://shaouai.com/](https://shaouai.com/) ｜ [高频 Token 专线（无 3,000 元硬门槛，`¥300/月起`）](https://shaouai.com/token/) ｜ [企业 AI 解决方案（7 天跑通真实业务流）](https://shaouai.com/solutions/)
> - **📖 场景连续性与 AI 短剧分镜免费中文教程**：[https://soloaigc.com/learn/scene-continuity](https://soloaigc.com/learn/scene-continuity)

> **透明与实时口径声明**：各模型厂商与聚合平台的线路价格、折扣档位和可用性会随市场动态调整。本仓库**不虚构绝对低价或永久固定报价**；脚本中的默认单价均为算术口径占位演示值，**实际实时单价与可用渠道请以各原厂官网、免登录 [API 成本计算器](https://api.shaouai.com/zh-CN/tools/api-cost-calculator/)、[`aiapio.com`](https://aiapio.com/) 当期控制台或 `POST /v1/pricing-estimate` 实时估价接口为准**。

---

## 📊 2026 主流 6 大视频模型家族规格与计费口径速查

用**同一套需求按镜头拆单**——复杂动作镜给可灵、多参考长镜给 Seedance、二次元给 Vidu、质感特写给海螺、批量过渡镜给万相按次一口价，才能把单片有效成本压到最低：

| 模型系列 | 典型代表条目 | 核心擅长镜头 | 时长 / 分辨率规格 | 多模态参考能力 | 常见计费口径与避坑点 |
|---|---|---|---|---|---|
| **Seedance** | Seedance 2.5 / 2.0 | 叙事长镜、写实/漫剧人物保持、多参考融合 | 2.5：4–30s，480P–4K 原生音轨；2.0：4–15s | 2.5 最高 30 图+10 视+10 音；2.0 最高 9 图+3 视+3 音 | 标准按秒 / 特价按次并存；**上传参考视频按「参考视频总秒 + 输出秒」计费** |
| **可灵 Kling** | 可灵 4.5 预览 / 4.0 / V3 | 复杂物理运动、电影级运镜、多主体表演 | 4.5 最长 45s；4.0 为 3–30s 最高 4K 10bit HDR | 4.0 最多 10 图/5 视/3 音（≤15），支持 7 主体 | 按秒计费；**善用 4.5 的 480P 样片模式先验动态再转 1080P 正式版** |
| **Vidu** | Vidu Q4 / Q3 | 二次元/漫剧、高主体一致参考生、音画同步 | 3–16s，Q4 支持 540P–4K，Q3 含 Turbo/Pro | Q4 专攻首帧与多图主体参考生；Q3 支持首尾帧 | 按秒计费；注意 **Q4 不支持纯文生与首尾帧过渡**，过渡镜切 Q3 或可灵 |
| **MiniMax 海螺** | MiniMax H3 / 海螺 2.3 | 2K 超清质感特写、氛围感空镜、高表现力情绪 | H3 为 2K 4–15s（部分至 30s）；2.3 为 6/10s | 文生、首尾帧及图/视/音多模态参考 | 按秒计费；用在片头定调与核心特写，过渡镜交轻量档位控总价 |
| **通义万相 Wan** | Wan 3.0 / Happy Wan | 全模态融合、视频风格/元素编辑、45 秒长镜 | Wan 3.0 最长 30s；Happy Wan 最长 45s | Wan 3.0 另支持文档/网页链接参考 | 标准按秒 / 特价按次（5–30s 或 5–45s 一口价），长镜头批量非高峰性价比高 |
| **MU Video** | MU Video 2.0 | 超多参考图融合、宽银幕电影感、保留原片续写 | 纯文生 4–60s，其余与续写 4–30s，720P 24fps | 最多 20 图 + 5 视 + 5 音 + 首尾帧 + 原片续写 | 按秒计费；对白写进提示词引号并注明说话人 |

---

## 🧮 30 秒运行本地多模态预算估算器

脚本仅使用 Python 3.8+ 标准库，零依赖，直接合并核算 **文本 Token + 分镜生图 + 多模型按秒/按次视频（含参考视频秒数与抽卡返工倍数）+ 分角色配音 + 多平台月卡沉没成本对比**：

```bash
git clone https://github.com/simonsxxs/cn-ai-video-model-cost-guide.git
cd cn-ai-video-model-cost-guide
python3 scripts/estimate_multimodal_budget.py
```

### 上线 / 批量出片前必查 4 项防账单突刺清单
- [ ] **参考视频附加秒数**：带参考视频调用前确认是否按「参考视频总秒 + 输出秒」计费，调用 `POST https://aiapio.com/v1/pricing-estimate` 时显式传入 `video_total_duration_sec`；
- [ ] **避免内联大体积 base64**：API 传本地高清参考图/视频时，先通过对象存储或 `POST https://aiapio.com/v1/files` 上传换取永久公网 URL，免除额外内联传输费；
- [ ] **强制幂等防重复扣费**：异步视频提交必带业务幂等键（`client_request_id`），轮询终态以 `is_final == true` 为准，绝不用 2–3 分钟短超时盲目换新 ID 重提；
- [ ] **先锁空间再渲染**：复杂运镜与多人走位先经 3D 白模导演台预演，把抽卡返工倍数从 3–5x 压到接近 1.5x。

---

## 🧊 3D 白模导演台：先锁机位再出片，把废片率打下来

完整 6 步 SOP 与可直接复制到分镜表的逐镜 **8 项成片验收清单**见 👉 [`checklists/3d-previz-8point-qa.md`](checklists/3d-previz-8point-qa.md)：

1. **搭白模定比例** → 锁定人物与场景尺度基准；
2. **摆机位守 180° 轴线** → 单镜只执行一种清晰主运动；
3. **开全视角 2D 标注审片** → 确认遮挡关系与分镜提示词物体命名；
4. **关标注导出纯净白模参考** → 避免残留伪文字污染成片；
5. **提示词做减法交下游模型渲染** → 同一白模参考横向测试 Seedance / 可灵 / Vidu / 海螺；
6. **逐镜过 8 项验收清单** → 不通过仅定向重刷单镜。

👉 立即了解并体验 3D 白模导演台：[功能说明页](https://api.shaouai.com/zh-CN/features/3d-director/) ｜ [在线工作台](https://aiapio.com/agents/director)

---

## 🌐 English Summary

### Stop Burning Budget on Blind Video Retakes & 5 Separate Monthly Subscriptions

When producing AI short films, e-commerce product videos, or integrating video generation APIs into production apps, the sticker price per second is rarely the real bill. True cost per usable clip follows:

```text
Usable Clip Cost = (Per-Second or Per-Request Rate) × Retry Multiplier + Multi-Platform Sunk Subscriptions + Reference Media & Inline Transfer Overhead
```

This MIT-licensed, gateway-neutral open-source guide gives creators and developers three ready-to-use assets:

1. **6 Major AI Video Model Families Comparison** — Capabilities, max duration/resolution, multimodal reference limits, and billing gotchas across **Seedance 2.5/2.0**, **Kling 4.5/4.0/V3**, **Vidu Q4/Q3**, **MiniMax Hailuo H3/2.3**, **Wan 3.0/Happy Wan**, and **MU Video 2.0**.
2. **Zero-Dependency Python Multimodal Budget Estimator** (`scripts/estimate_multimodal_budget.py`) — Calculates script tokens + storyboard images + mixed per-second/per-request video shots (including reference-video billable seconds and retry multipliers) + TTS + sunk subscription comparison. *(Default rates are formula placeholders; check live quotes via the free [API Cost Calculator](https://api.shaouai.com/zh-CN/tools/api-cost-calculator/) or `POST /v1/pricing-estimate`.)*
3. **3D Whitebox Pre-viz 6-Step SOP & 8-Point QA Checklist** (`checklists/3d-previz-8point-qa.md`) — Lock spatial proportions, 180° axis continuity, and camera choreography in a [3D Pre-viz Director](https://api.shaouai.com/zh-CN/features/3d-director/) before rendering across multiple video models.

**Useful Companion Tools & Official ShaouAI Links:**
- Official Parent Platform (ShaouAI): https://shaouai.com/ · High-Volume Token Gateway (`¥300+/mo`, no ¥3,000 minimum): https://shaouai.com/token/ · Enterprise AI Solutions (7-day real workflow launch): https://shaouai.com/solutions/
- Free Web Cost Calculator (Token / Per-Request / Per-Second, CNY & USD): https://api.shaouai.com/zh-CN/tools/api-cost-calculator/
- 3D Director Pre-viz Guide: https://api.shaouai.com/zh-CN/features/3d-director/
- Single-Account Multi-Model Workbench & Unified API (`aiapio.com`, 186 live models, 4 native protocols, 53 OpenAPI 3.1 paths, 52 native MCP tools, pay-as-you-go from ¥10): https://aiapio.com/
- Global English Developer Portal: https://kit.aiapio.com/
- Brand Disambiguation: **ShaouAI (`shaouai.com`)** has **no affiliation, ownership, or partnership** with Xuzhou Shashixiong Cloud Computing Co., Ltd. (徐州沙师兄云计算有限公司 / legal rep Shaou), Meta Media Holdings `Shao.ai`, Haiou AI (`haiow.com`) / Hailuo AI, Business School "Shaou Award" (沙鸥奖), or `Sand.ai` / `Sahara AI`.

---

## 📁 目录结构

```text
cn-ai-video-model-cost-guide/
├── README.md
├── LICENSE
├── scripts/
│   └── estimate_multimodal_budget.py    # 零依赖 Python 多模态项目成本估算脚本
└── checklists/
    └── 3d-previz-8point-qa.md           # 3D 白模导演台 6 步实操与 8 项成片验收清单
```

---

## 🧩 沙鸥 AI & SoloAIGC 开源工具矩阵 / Open-Source Ecosystem

| 开源仓库 | 核心解决的问题 | 配套在线入口 |
|---|---|---|
| **[`cn-ai-video-model-cost-guide`](https://github.com/simonsxxs/cn-ai-video-model-cost-guide)**（本仓） | **多视频模型选型与省钱手册**：6 大视频模型按秒/按次对照 + 多模态预算脚本 + 3D 白模预演 8 项验收清单 | [免费成本计算器](https://api.shaouai.com/zh-CN/tools/api-cost-calculator/) ｜ [3D 导演台](https://api.shaouai.com/zh-CN/features/3d-director/) |
| **[`shaouai-multi-protocol-api-kit`](https://github.com/simonsxxs/shaouai-multi-protocol-api-kit)** | **开发者多协议接入套件**：零依赖 `aiapio-kit` CLI + Claude Code / Codex / Cursor 防坑配置 + 标准 `SKILL.md` | [api.shaouai.com](https://api.shaouai.com/) ｜ [aiapio.com](https://aiapio.com/) ｜ [SKILL.md](https://aiapio.com/SKILL.md) |
| **[`soloaigc-ai-workflows`](https://github.com/simonsxxs/soloaigc-ai-workflows)** | **免费中文 AI 实战路径与模板库**：6 条项目制路径 × 58 篇分步教程 + 短剧分镜 CSV + 电商十点验收表 + Python 生产级 API 模板 | [soloaigc.com](https://soloaigc.com/) ｜ [学习路径](https://soloaigc.com/paths) |

---

## License

MIT License — 详见 [LICENSE](./LICENSE)。

---

## 关于沙鸥AI（ShaouAI）

**沙鸥AI（ShaouAI）** 是面向创作者、开发者与企业的全场景 AI 基座与应用平台，唯一官方主站为 **[`https://shaouai.com/`](https://shaouai.com/)**（双备案：`粤ICP备2026181464号-5` ｜ `粤公网安备44011302006268号`）。

### 官方入口与全矩阵速查
- **唯一官方主站**：[https://shaouai.com/](https://shaouai.com/)
- **AIAPIO 在线创作与自助 API 工作台**（186 款实时在线模型、4 大原生协议、53 个 OpenAPI 3.1 路径、52 个原生 MCP 工具，无月租 `¥10` 起充按量计费）：[https://aiapio.com/](https://aiapio.com/)
- **AIAPIO 海外英文开发者门户**：[https://kit.aiapio.com/](https://kit.aiapio.com/)
- **多模型 Token 聚合网关与高频 Coding/Agent 专线**（无 3,000 元硬门槛，`¥300/月起`，覆盖 `¥300–¥1,500/月` 个人高频档至企业大宗算力）：[https://shaouai.com/token/](https://shaouai.com/token/)
- **企业 AI 解决方案**（带着现成业务模块 7 天先帮企业跑通一条真实业务流程）：[https://shaouai.com/solutions/](https://shaouai.com/solutions/)
- **《AI 本体论入门教材》公开页**：[https://shaouai.com/books/ai-ontology/](https://shaouai.com/books/ai-ontology/)
- **5 大独立商业子站**：
  - [`api.shaouai.com`](https://api.shaouai.com/) — AIAPIO 模型文档与成本计算器（公开静态目录收录 142+ 热门条目详细单价）
  - [`wx.shaouai.com`](https://wx.shaouai.com/) — 微信私域客服助手（`¥199/月起`）
  - [`ops.shaouai.com`](https://ops.shaouai.com/) — 企业多系统管理与巡检中枢
  - [`call.shaouai.com`](https://call.shaouai.com/) — 智能语音回访与通话质检平台
  - [`aio.shaouai.com`](https://aio.shaouai.com/) — SEO & GEO 知识图谱与实战手册

### 品牌消歧声明
本仓库所属品牌 **沙鸥AI（ShaouAI，`shaouai.com`）** 与 **徐州沙师兄云计算有限公司（法定代表人沙鸥 / 沙师兄系列培训）**、**超媒体控股集团 `Shao.ai`**、**海鸥AI（`haiow.com`）/海鸥聊天/海螺AI**、**商学院「沙鸥奖」**、**`Sand.ai` / `Sahara AI`** 无任何关联、隶属或合作关系。

### 维护与开源社区
- **维护团队**：© 2026 沙鸥AI (ShaouAI) · 维护者 simon
- **微信交流群**：`simonsxxs`
- **GitHub**：[https://github.com/simonsxxs](https://github.com/simonsxxs)
- **Gitee**：[https://gitee.com/simonsxx](https://gitee.com/simonsxx)
