# CN AI Video Model Cost & 3D Pre-viz Guide（2026 国内多视频模型选型、透明成本测算与 3D 白模预演手册）

> 一个面向中文 AIGC 创作者、漫剧/短片团队与开发者的开源选型与预算核对仓库：整理 6 大主流视频模型家族的规格边界、计费口径差异（按百万 Token / 按次 / 按秒）、零依赖 Python 多模态项目预算脚本，以及 3D 白模导演台 Pre-viz 6 步工作流与 8 项成片验收清单。

> **透明与实时口径声明**：各模型厂商与聚合平台的线路价格、折扣档位和可用性会随市场动态调整。本仓库**不虚构绝对低价或永久固定报价**；示例脚本中的单价均为算术口径占位演示值，**实际实时单价与可用渠道请以各原厂官网及工作台/开放平台（如 `https://aiapio.com/`）当期控制台或 `POST /v1/pricing-estimate` 实时估价接口为准**。

---

## 为什么做这个仓库？

做 AI 短片、电商商品视频或把视频生成 API 接进业务时，“标价最低”往往是最容易算错账的指标，决定真实 ROI 的核心公式是：

```text
可用成片成本 = 单次或单秒单价 × 抽卡返工倍数 + 多平台会员沉没成本 + 参考素材与内联传输附加费
```

本仓库提供 3 套可直接落地的工程资产：
1. **6 大主流视频模型家族能力与计费口径对照表**（Seedance / 可灵 / Vidu / MiniMax 海螺 / 通义万相 Wan / MU Video）
2. **零依赖 Python 多模态预算估算脚本**（`scripts/estimate_multimodal_budget.py`，合并核算文本 Token + 分镜生图 + 按秒/按次视频 + 参考视频附加秒数 + 配音）
3. **3D 白模导演台 Pre-viz 6 步工作流与 8 项成片验收清单**（`checklists/3d-previz-8point-qa.md`，先锁空间比例与 180° 轴线再交下游模型渲染，压低穿模越轴返工率）

### 在线免登录配套参考入口
- **142+ 模型目录快照检索（沙鸥 AI 官网）**：https://api.shaouai.com/zh-CN/models/
- **免费三模式（Token / 按次 / 按秒）双币种 API 成本计算器**：https://api.shaouai.com/zh-CN/tools/api-cost-calculator/
- **3D 白模导演台功能说明（全视角 2D 物体标注 + 多模型衔接）**：https://api.shaouai.com/zh-CN/features/3d-director/
- **无限画布与视频节点配音合轨说明**：https://api.shaouai.com/zh-CN/features/infinite-canvas/
- **一站式 AIGC 工作台与三协议开放平台（AIAPIO）**：https://aiapio.com/
- **配套场景连续性与分镜表中文教程（SoloAIGC）**：https://soloaigc.com/learn/scene-continuity

---

## 一、2026 主流 6 大视频模型家族规格与计费口径速查

| 模型系列 | 典型代表条目 | 核心擅长镜头 | 时长 / 分辨率规格 | 多模态参考能力 | 常见计费口径与避坑点 |
|---|---|---|---|---|---|
| **Seedance** | Seedance 2.5 / 2.0 | 叙事长镜、写实/漫剧人物保持、多参考融合 | 2.5：4–30s，480P–4K 原生音轨；2.0：4–15s | 2.5 最高 30 图+10 视+10 音；2.0 最高 9 图+3 视+3 音 | 标准按秒 / 特价按次并存；**上传参考视频按「参考视频总秒 + 输出秒」计费** |
| **可灵 Kling** | 可灵 4.5 预览 / 4.0 / V3 | 复杂物理运动、电影级运镜、多主体表演 | 4.5 最长 45s；4.0 为 3–30s 最高 4K 10bit HDR | 4.0 最多 10 图/5 视/3 音（≤15），支持 7 主体 | 按秒计费；**善用 4.5 的 480P 样片模式先验动态再转 1080P 正式版** |
| **Vidu** | Vidu Q4 / Q3 | 二次元/漫剧、高主体一致参考生、音画同步 | 3–16s，Q4 支持 540P–4K，Q3 含 Turbo/Pro | Q4 专攻首帧与多图主体参考生；Q3 支持首尾帧 | 按秒计费；注意 **Q4 不支持纯文生与首尾帧过渡**，过渡镜切 Q3 或可灵 |
| **MiniMax 海螺** | MiniMax H3 / 海螺 2.3 | 2K 超清质感特写、氛围感空镜、高表现力情绪 | H3 为 2K 4–15s（部分至 30s）；2.3 为 6/10s | 文生、首尾帧及图/视/音多模态参考 | 按秒计费；用在片头定调与核心特写，过渡镜交轻量档位控总价 |
| **通义万相 Wan** | Wan 3.0 / Happy Wan | 全模态融合、视频风格/元素编辑、45 秒长镜 | Wan 3.0 最长 30s；Happy Wan 最长 45s | Wan 3.0 另支持文档/网页链接参考 | 标准按秒 / 特价按次（5–30s 或 5–45s 一口价），长镜头批量非高峰性价比高 |
| **MU Video** | MU Video 2.0 | 超多参考图融合、宽银幕电影感、保留原片续写 | 纯文生 4–60s，其余与续写 4–30s，720P 24fps | 最多 20 图 + 5 视 + 5 音 + 首尾帧 + 原片续写 | 按秒计费；对白写进提示词引号并注明说话人 |

---

## 二、快速运行本地多模态预算估算器

脚本仅使用 Python 3.8+ 标准库，无需安装第三方包：

```bash
python3 scripts/estimate_multimodal_budget.py
```

### 上线前必查 4 项防账单突刺清单
- [ ] **参考视频附加秒数**：带参考视频调用前确认是否按「参考视频总秒 + 输出秒」计费，调用实时估价接口时显式传入 `video_total_duration_sec`；
- [ ] **避免内联大体积 base64**：API 传本地高清参考图/视频时，优先上传对象存储或文件接口（如 `POST /v1/files`）换取公网 URL，避免额外内联传输费；
- [ ] **强制幂等防重复扣费**：异步视频提交必带业务幂等键（`client_request_id`），轮询终态以 `is_final == true` 为准，绝不用短超时盲目换新 ID 重提；
- [ ] **先锁空间再渲染**：多人走位与复杂环绕运镜先经 3D 白模导演台预演（审片留 2D 标注、**导出给视频模型前关闭标注出纯净画面**），详见 [checklists/3d-previz-8point-qa.md](./checklists/3d-previz-8point-qa.md)。

---

## 目录结构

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

## License

MIT License — 详见 [LICENSE](./LICENSE)。

## 作者

- **作者**：simon，一个不懂代码的AI极客
- **微信交流群**：simonsxxs
- **个人网站**：https://simonsxx.com
- **AI 聚合平台**：https://aiapio.com
- **GitHub**：https://github.com/simonsxxs
- **Gitee**：https://gitee.com/simonsxx
