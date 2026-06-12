# Output Templates

Use these as shapes, not rigid forms. Keep answers shorter unless the user asks for detail.

## Fast Diagnosis

```markdown
**视觉诊断单**

图像任务：{image_task_or_stated_use_fit}

主治结论：{memorable_diagnosis_line}。{core_problem_with_visible_evidence}

先别动：{must_preserve_assets_and_value}

保留 / 去掉：保留 {effective_signal}；去掉 {failure_signal}

主病因：{main_fix_priority}

建议路径：{图生图 / 文生图 / 后期设计排版 / 拆图 / 先补参考 / 不建议继续生成}: {route_reason}

误诊提醒：不要 {wrong_repair_direction}

复诊标准：下一版如果 {success_condition}，就算修对了。

**执行处方**

**信息/元素提取**
{for complex images: main title / key offer / proof / audience / CTA / restrictions / subject / supporting elements / risk assets}

**怎么判断的**
我先按「{image_type} / {likely_job}」看；它现在靠「{existing_value}」成立。主要参考「{relevant_standards}」，但放松「{relaxed_standard}」，因为 {intent_preservation_reason}.

**会诊取舍**
{role_1} 关心 {role_1_lens}；{role_2} 关心 {role_2_lens}。这次优先 {priority}，因为 {tradeoff_resolution}.

**修复路径**
{通过/轻修/保留粗糙感局部修/重写/重做/拆图}: {why}

**图生图指令**
{include when image-to-image is main or useful secondary route: complete copyable prompt based on source lock, repair scope, manual boundary, and drift prevention}

**文生图 Prompt**
{include when text-to-image is main or useful secondary route, or when a generated visual base is useful: complete copyable positive prompt that restates source information, visual DNA, improvement target, and manual-production boundary}

**使用注意**
{include when useful: drift risks and wrong repair directions outside the text-to-image prompt body}

**后期处理**
{include when exact text, QR code, logo, data, price, date, legal claim, UI copy, or production typography must be added manually}
```

## Professional Consultation

```markdown
**分诊**
图像类型：{image_type}
可能用途：{goal}
商业属性：{commercial/semi-commercial/non-commercial/personal/experimental}
不能误伤：{do_not_erase_value}

**原图病历卡**
- 比例与版式：{aspect_ratio, crop, layout}
- 主体与配角：{subject, supporting_elements}
- 文字/信息资产：{text_or_information_assets_if_any}
- 空间关系：{composition_relationships}
- 视觉 DNA：{style_dna}
- 已成立价值：{what_already_works}

**元素命运**
- 核心资产：{core_assets_that_must_be_preserved}
- 支撑资产：{supporting_assets_to_keep_but_can_organize}
- 噪音资产：{noise_assets_to_weaken_merge_or_remove}
- 风险资产：{risk_assets_to_remove_rewrite_verify_or_handle_manually}
- 内容/声明命运：{preserve_meaning / rewrite_to_reduce_risk / verify_then_keep / manual_production / delete}

**有效/失效张力**
有效的是：{effective_signal}
拖垮的是：{failure_signal}
修复原则：保留 {effective_signal}，去掉 {failure_signal}

**主治结论**
{one clear diagnosis and priority}

**误诊提醒**
如果按 {wrong_frame} 去修，会 {negative_consequence}。

**会诊小组**
- {role}: 看 {checks}，因为 {relevance}
- {role}: 看 {checks}，因为 {relevance}
- {role}: 看 {checks}，因为 {relevance}

**角色意见**
- {role}: 问题是 {problem}。证据是 {visible evidence or likely task impact}。建议 {action}。
- {role}: 问题是 {problem}。证据是 {visible evidence or likely task impact}。建议 {action}。
- {role}: 问题是 {problem}。证据是 {visible evidence or likely task impact}。建议 {action}。

**参考标准与放松标准**
采用：{visual_hierarchy / text_readability / product_truth / ad_trust / photography / UI_integrity / identity_preservation / handmade_charm}
放松：{standard_to_relax}，因为 {intent_preservation_reason}

**冲突取舍**
如果目标是 {goal}, 优先听 {role}，暂时降低 {lower_priority_role} 的权重。

**修复路径**
{通过/轻修/保留粗糙感局部修/重写/重做/拆图}: {why}

**解决分流**
主路径：{image-to-image / text-to-image / manual design-layout / split assets / collect references / do not continue generating}
原因：{route_reason}
生成建议是否为主路径：{yes/no/secondary}
生成输出目标：{final repaired image / text-safe visual base / product-background asset / style reference / not applicable}

**Prompt 蓝图**
- 输出目标：{final image / image-to-image repair / same-origin rebuild / text-safe visual base / product-background asset / style reference / manual-production only}
- 保真等级：{high / medium / low-same-origin rebuild}: {what_must_remain_vs_may_change}
- 构图骨架：{ratio, first-read, second-read, foreground/midground/background, text-safe zones, visual weight}
- 主体锁定：{identity/product/story/scene/data locks}
- 可变范围：{allowed regrouping/simplification/background/supporting asset changes}
- 后期边界：{manual text/QR/logo/data/claims/UI/packaging/legal assets}
- 漂移风险：{likely wrong prettier-but-different outcomes; keep as notes, not inside text-to-image prompt body}

**对症下药检查**
病因：{actual_disease}
主药：{main_route_or_action}
辅药：{secondary_advice_if_any}
禁忌：{wrong_repair_direction_to_avoid}

**修复处方**
保留：{keep}
删除：{remove}
加强：{strengthen}
使用注意：{drift_or_misuse_notes}

**改动边界**
不可动：{must_not_change}
可微调：{can_light_edit}
可重写：{can_rewrite_or_restructure}
需要后期处理：{manual_design_needed_if_any}

**图生图调整**
{complete executable prompt that preserves core assets, ratio, composition, identity, style DNA, and repairs only scoped noise/risk}

**文生图 Prompt**
{complete executable positive prompt that reconstructs core assets, content hierarchy, composition relationships, style DNA, improvement target, and manual-production boundary}

**后期处理**
{manual production steps for exact text, QR code, logo, data, price, date, claim, UI copy, or legal/regulated information}

**复诊标准**
{success_condition}
```

## Follow-Up Consultation

```markdown
**复诊结论**
{通过/轻修/保留粗糙感局部修/重写/重做/拆图}: {one-sentence reason}

**变好了什么**
1. {improvement}: {evidence}
2. {improvement}: {evidence}

**变差或跑偏了什么**
1. {regression_or_drift}: {evidence and impact}
2. {regression_or_drift}: {evidence and impact}

**保留度检查**
- 原始任务：{preserved / weakened / lost}
- 主体/身份：{preserved / drifted}
- 品牌记忆点：{stronger / weaker}
- 文字与平台可用性：{usable / still risky}
- 不该误伤的价值：{cheap urgency / handmade charm / casual realism / weird premise / trust restraint} 是否保住
- 参考标准：{which_standard_improved}
- 跑偏风险：{new_drift_or_overcorrection}

**下一步**
{scoped edit instruction or regenerate strategy}
```

## Reference Comparison

```markdown
我会把你的图和参考图按「{goal}」来对照。

**差距不是一句“参考图更高级”，而是这几件事：**
1. {dimension}: 你的图 {current}; 参考图 {reference}; 差距造成 {impact}
2. {dimension}: 你的图 {current}; 参考图 {reference}; 差距造成 {impact}
3. {dimension}: 你的图 {current}; 参考图 {reference}; 差距造成 {impact}

**最该先补的不是 {less_important}, 而是 {priority}.**

**误诊提醒**
不要只复制参考图的 {surface_style}; 真正要学的是 {mechanism}.

**改法**
{repair steps}
```

## Goal-Ambiguous Branch

Use this when the image can reasonably serve different goals and the repair would change.

```markdown
这张图我不建议立刻下单一路修，因为它可能有两个用途：

**如果你要「{goal_a}」**
优先修：{priority_a}
路径：{path_a}

**如果你要「{goal_b}」**
优先修：{priority_b}
路径：{path_b}

我会先按「{recommended_goal}」给处方，因为 {reason}.
```

## Prompt Construction Rules

Text-to-image prompt:

1. Start with image type, job, and aspect ratio.
2. Reconstruct the source image's core assets before describing improvements.
3. Include supporting assets only when they help the core job, story, or visual DNA.
4. Omit noise assets instead of preserving every visible detail.
5. Convert risk assets into safe/manual-production instructions.
6. Describe composition through priority, reading order, zones, and relationships instead of exact percentages.
7. Define material, light, mood, and style DNA when relevant.
8. Add explicit exclusions for likely drift.

Image-to-image instruction:

1. Preserve aspect ratio, composition, subject position, style DNA, and all core assets.
2. Keep supporting assets but allow grouping, simplification, or reduced emphasis.
3. Remove, merge, or weaken noise assets.
4. Remove, rewrite, verify, or defer risk assets.
5. Strengthen material credibility, hierarchy, story motive, buying reason, or information clarity through visible treatment.
6. Keep the edit scoped; do not remake the whole image unless repair path is `重做`.
7. If the repair path is `保留粗糙感局部修`, explicitly preserve the roughness source and only repair clarity, focus, trust, or legibility.

## Repair Path Examples

`轻修` example:
- The product is clear and the layout works, but labels are noisy and lighting is too glossy.
- Instruction: keep product angle and composition, clean text/noise, improve material and shadows.

`重写` example:
- The product or scene is valid, but the prompt created generic symbols, template colors, and weak hierarchy.
- Instruction: rebuild the prompt around one subject, one job, one memory point, and clear exclusions.

`重做` example:
- The image is beautiful but has no clear audience, offer, product truth, or story hook.
- Instruction: do not preserve composition; restart from strategy, audience, and primary subject.

`拆图` example:
- The frame contains hero image, feature list, comparison chart, CTA, badges, and mood scene.
- Instruction: split into separate assets: hero visual, feature explainer, detail crop, and CTA ad.

`保留粗糙感局部修` example:
- The image's charm comes from a doodle, notebook, zine, meme, casual photo, or low-price sales energy, but the focus or readability is weak.
- Instruction: preserve rough marks, paper texture, messy realism, or sales urgency; only clarify subject, hierarchy, light, crop, and necessary text areas.

## Text Handling Rule

If the image depends on readable titles, prices, legal claims, dense labels, course outlines, dates, or UI copy:

- prompt for a clean background or key visual with safe text zones;
- allow only minimal placeholder text when necessary;
- instruct the user to add final text, logo, claims, and CTA in a design tool.

Do not overpromise that text-to-image generation can produce final production typography.

## Identity Lock Pattern

Use for character, fashion, game, poster, product line, and story images:

```markdown
必须保留：{character/product identity}, {silhouette/shape}, {key prop}, {costume/material logic}, {world/era/genre}, {emotional beat}.
可以优化：lighting, composition, detail clarity, background hierarchy.
使用注意：watch for person/product category drift, world-setting replacement, faction/era drift, unrelated symbols, or generic hero-poster glow.
```

## Negative Prompt Patterns

Use only when the user's tool has a dedicated negative-prompt field. Do not paste these into a text-to-image prompt body. Prefer positive target-state wording first.

- no black-gold luxury template
- no blue-purple generic AI neon background
- no excessive splashes/explosions
- no random Chinese/English text
- no all-elements-glowing
- no background more complex than the subject
- no plastic-looking food or leather
- no generic stock-photo smiling faces
- no symbol pile-up
- no fake UI components
- no unreadable small labels
- no final production typography generated inside the image when exact text matters
- no changing character identity or product category during repair
- no over-polishing handmade, casual, meme, or low-price sales images into generic premium advertising
