#!/usr/bin/env python3
"""
多模态 AI 短片/视频项目成本预算估算器（公式口径演示版，Python 3.8+ 零依赖）

注意：以下默认单价（unit_price_demo 等）仅为算术口径占位示例，不代表任何平台真实实时报价。
实际单价请以各平台当期价格页、免费在线成本计算器（https://api.shaouai.com/zh-CN/tools/api-cost-calculator/）
或开放平台实时估价接口（POST https://aiapio.com/v1/pricing-estimate）返回为准。
"""

from dataclasses import dataclass
from typing import List


@dataclass
class VideoShotBatch:
    label: str                           # 镜头分组名称，如“主力动作镜”
    model_hint: str                      # 选型模型，如 kling-v4-5-preview / seedance-2-5
    billing_unit: str                    # "per_second" 或 "per_request"
    unit_price_demo: float               # 假设示例单价（CNY），请替换为实时报价
    shot_count: int                      # 最终需要交付的镜头数
    output_sec_per_shot: float           # 每镜头输出秒数
    ref_video_sec_per_shot: float = 0.0  # 参考视频附加秒数（按输入+输出总秒计费的模型适用）
    retry_multiplier: float = 1.8        # 预估抽卡返工倍数（如 1.8 代表平均抽 1.8 次过 1 镜）


def estimate_project_budget(
    input_tokens_k: float,
    output_tokens_k: float,
    demo_in_price_per_1m: float,
    demo_out_price_per_1m: float,
    image_count: int,
    image_retry: float,
    demo_image_price: float,
    video_batches: List[VideoShotBatch],
    tts_lines: int,
    demo_tts_price_per_line: float,
    multi_platform_monthly_sub_demo: float,
) -> dict:
    text_cost = (input_tokens_k / 1000.0) * demo_in_price_per_1m + (
        output_tokens_k / 1000.0
    ) * demo_out_price_per_1m
    image_cost = image_count * image_retry * demo_image_price
    tts_cost = tts_lines * demo_tts_price_per_line

    video_base_total = 0.0
    video_effective_total = 0.0

    print("=== 多模态视频项目成本拆解（公式口径示例，单价请替换为实时值）===\n")
    print(f"1. 文本剧本/分镜（按百万 Token）: ¥{text_cost:.2f}")
    print(f"2. 角色/分镜生图（按张 × 抽卡） : ¥{image_cost:.2f}（{image_count} 镜 × {image_retry:.1f} 倍）")
    print(f"3. 分角色配音与重刷（按句示例） : ¥{tts_cost:.2f}（{tts_lines} 句）")
    print("4. 视频分镜明细（按模型拆单）:")

    for b in video_batches:
        if b.billing_unit == "per_second":
            billable_sec = b.output_sec_per_shot + b.ref_video_sec_per_shot
            one_shot_base = billable_sec * b.unit_price_demo
        else:
            one_shot_base = b.unit_price_demo

        batch_base = one_shot_base * b.shot_count
        batch_effective = batch_base * b.retry_multiplier
        video_base_total += batch_base
        video_effective_total += batch_effective

        print(
            f"   - {b.label} [{b.model_hint} | {b.billing_unit}]: "
            f"无返工基准 ¥{batch_base:.2f} -> 含 {b.retry_multiplier:.1f}x 抽卡有效成本 ¥{batch_effective:.2f}"
        )

    payg_total = text_cost + image_cost + tts_cost + video_effective_total
    print("\n--- 汇总对比 ---")
    print(f"视频无返工理论基准       : ¥{video_base_total:.2f}")
    print(f"视频含抽卡有效成本       : ¥{video_effective_total:.2f}")
    print(f"单账号按需全流程总计     : ¥{payg_total:.2f}")
    print(
        f"若叠加多平台闲置月卡示例 : ¥{payg_total + multi_platform_monthly_sub_demo:.2f}"
        f"（其中沉没会员示例 ¥{multi_platform_monthly_sub_demo:.2f}）"
    )
    return {
        "text_cost": round(text_cost, 2),
        "image_cost": round(image_cost, 2),
        "tts_cost": round(tts_cost, 2),
        "video_base_total": round(video_base_total, 2),
        "video_effective_total": round(video_effective_total, 2),
        "payg_total": round(payg_total, 2),
    }


if __name__ == "__main__":
    demo_batches = [
        VideoShotBatch(
            label="复杂动作镜（先样片后高清，低返工）",
            model_hint="kling-v4-5-preview",
            billing_unit="per_second",
            unit_price_demo=0.50,
            shot_count=6,
            output_sec_per_shot=5.0,
            retry_multiplier=1.5,
        ),
        VideoShotBatch(
            label="多图参考长镜头（带 5s 参考视频）",
            model_hint="seedance-2-5",
            billing_unit="per_second",
            unit_price_demo=0.45,
            shot_count=4,
            output_sec_per_shot=10.0,
            ref_video_sec_per_shot=5.0,
            retry_multiplier=1.6,
        ),
        VideoShotBatch(
            label="批量过渡镜（特价按次一口价）",
            model_hint="wan-3-0-special",
            billing_unit="per_request",
            unit_price_demo=2.00,
            shot_count=8,
            output_sec_per_shot=8.0,
            retry_multiplier=2.0,
        ),
    ]

    estimate_project_budget(
        input_tokens_k=120.0,
        output_tokens_k=30.0,
        demo_in_price_per_1m=2.0,
        demo_out_price_per_1m=8.0,
        image_count=20,
        image_retry=2.0,
        demo_image_price=0.25,
        video_batches=demo_batches,
        tts_lines=45,
        demo_tts_price_per_line=0.05,
        multi_platform_monthly_sub_demo=198.0,
    )
