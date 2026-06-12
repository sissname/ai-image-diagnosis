#!/usr/bin/env python3
"""
Render AI image diagnosis visual output as three PNG cards.

Input: a JSON payload following references/visual-output-system.md.
Output: verdict, evidence, and execution PNG files with equal width and adaptive height.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from string import Template
from typing import Any

from PIL import Image


CARD_WIDTH = 560
SHOT_WIDTH = 1120


def esc(value: Any) -> str:
    return html.escape("" if value is None else str(value), quote=True)


def as_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(v) for v in value if str(v).strip()]
    text = str(value).strip()
    return [text] if text else []


def slug(value: str) -> str:
    value = re.sub(r"[^a-zA-Z0-9_-]+", "-", value.strip()).strip("-")
    return value or "diagnosis"


def find_chrome() -> str:
    candidates = [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return candidate
    for name in ["google-chrome", "chromium", "chromium-browser", "microsoft-edge"]:
        found = shutil.which(name)
        if found:
            return found
    raise RuntimeError("No Chrome/Chromium executable found for screenshot rendering.")


def image_size(path: str | None) -> tuple[int, int] | None:
    if not path:
        return None
    image = Path(path)
    if not image.exists():
        return None
    try:
        with Image.open(image) as opened:
            return opened.size
    except Exception:
        return None


def list_rows(items: list[str], labels: list[str] | None = None) -> str:
    rows = []
    for index, item in enumerate(items):
        label = labels[index] if labels and index < len(labels) else f"{index + 1:02d}"
        rows.append(
            f'<div class="row"><b>{esc(label)}</b><span>{esc(item)}</span></div>'
        )
    return "\n".join(rows)


def action_rows(actions: Any) -> str:
    rows = []
    if isinstance(actions, dict):
        actions = [{"title": k, "body": v} for k, v in actions.items()]
    for action in actions or []:
        if isinstance(action, str):
            title, body = "ACTION", action
        else:
            title = action.get("title") or action.get("label") or "ACTION"
            body = action.get("body") or action.get("text") or ""
        rows.append(
            '<section class="action">'
            f"<h3>{esc(title)}</h3>"
            f"<p>{esc(body)}</p>"
            "</section>"
        )
    return "\n".join(rows)


def evidence_items(points: list[dict[str, Any]]) -> str:
    if not points:
        return ""
    return "\n".join(
        '<div class="evidence-item">'
        f"<b>{esc(point.get('id') or f'{i + 1:02d}')}</b>"
        f"<span>{esc(point.get('text') or '')}</span>"
        "</div>"
        for i, point in enumerate(points)
    )


def evidence_pins(points: list[dict[str, Any]]) -> str:
    pins = []
    for i, point in enumerate(points[:5]):
        if point.get("x") is None or point.get("y") is None:
            continue
        pid = esc(point.get("id") or f"{i + 1:02d}")
        x = max(0, min(100, float(point.get("x"))))
        y = max(0, min(100, float(point.get("y"))))
        pins.append(
            f'<div class="pin" style="left:{x}%;top:{y}%;">{pid}</div>'
        )
    return "\n".join(pins)


CSS = r"""
*{box-sizing:border-box} body{margin:0;background:#ded4c6;color:#11100e;font-family:"Avenir Next","PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif}.card{width:560px;position:relative;overflow:hidden;border:2px solid #11100e;background:radial-gradient(circle at 88% 8%,rgba(242,40,54,.13),transparent 22%),linear-gradient(180deg,#f5efe3,#ebe1d2)}.card:before{content:"";position:absolute;inset:0;opacity:.06;pointer-events:none;background-image:linear-gradient(#11100e 1px,transparent 1px),linear-gradient(90deg,#11100e 1px,transparent 1px);background-size:34px 34px}.inner{position:relative;z-index:1;padding:30px}.top{display:flex;justify-content:space-between;gap:18px;align-items:flex-start;padding-bottom:18px;border-bottom:2px solid #11100e}.brand{color:#f22836;font-size:11px;line-height:1;font-weight:1000;letter-spacing:.2em;text-transform:uppercase}.card-title{margin-top:8px;font-size:27px;line-height:.96;font-weight:1000;letter-spacing:-.06em}.case{min-width:88px;padding:10px 12px;color:#fff;background:#11100e;text-align:center;font-size:11px;line-height:1.15;font-weight:1000;letter-spacing:.12em;text-transform:uppercase}.tagline{margin-top:18px;display:inline-flex;padding:7px 10px;border:1.5px solid #11100e;color:#f22836;background:rgba(255,255,255,.4);font-size:11px;font-weight:1000;letter-spacing:.12em;text-transform:uppercase}.disease{margin:18px 0 0;font-size:76px;line-height:.82;font-weight:1000;letter-spacing:-.11em}.red{color:#f22836}.verdict{margin:22px 0 0;padding:18px 18px 20px;color:#fff;background:#11100e;font-size:30px;line-height:1.12;font-weight:1000;letter-spacing:-.05em}.verdict em{color:#ffe15f;font-style:normal}.subline{margin-top:14px;color:rgba(17,16,14,.74);font-size:14px;line-height:1.62}.meta-row{margin-top:22px;display:grid;grid-template-columns:1fr 1fr;border-top:1.5px solid #11100e;border-bottom:1.5px solid #11100e}.meta{padding:13px 0;border-right:1px solid rgba(17,16,14,.72)}.meta:last-child{border-right:0;padding-left:16px}.label{display:block;color:#746b60;font-size:10px;line-height:1;font-weight:1000;letter-spacing:.13em;text-transform:uppercase}.value{display:block;margin-top:8px;font-size:18px;line-height:1.16;font-weight:950;letter-spacing:-.03em}.priority,.evidence-list,.action-list{margin-top:20px;display:grid;gap:10px}.row{display:grid;grid-template-columns:84px 1fr;gap:14px;align-items:start;padding:11px 0;border-bottom:1px solid rgba(17,16,14,.18);font-size:14px;line-height:1.45}.row b{color:#f22836;font-size:12px;letter-spacing:.08em}.warning{margin-top:22px;display:grid;grid-template-columns:78px 1fr;border:2px solid #11100e;transform:rotate(-1deg);background:#ffe15f}.warning b{display:grid;place-items:center;color:#fff;background:#11100e;font-size:12px;letter-spacing:.12em}.warning span{padding:12px 14px;font-size:14px;line-height:1.42;font-weight:900}.image-frame{position:relative;margin-top:22px;width:100%;border:2px solid #11100e;background:#ddd2c3;overflow:hidden}.image-frame img{width:100%;height:auto;display:block}.image-frame:after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(242,40,54,.75) 1px,transparent 1px),linear-gradient(rgba(242,40,54,.75) 1px,transparent 1px);background-size:25% 25%;opacity:.12}.pin{position:absolute;z-index:4;display:grid;place-items:center;width:34px;height:34px;transform:translate(-50%,-50%);color:#fff;background:#f22836;border:2px solid #11100e;font-size:13px;font-weight:1000}.evidence-item{display:grid;grid-template-columns:40px 1fr;border:1.5px solid #11100e;background:rgba(255,255,255,.42);font-size:13px;line-height:1.42}.evidence-item b{display:grid;place-items:center;color:#fff;background:#11100e;font-size:12px}.evidence-item span{padding:11px 12px}.route-head{margin-top:20px;padding:18px;color:#fff;background:#11100e}.route-head .small{color:#ffe15f;font-size:11px;font-weight:1000;letter-spacing:.14em;text-transform:uppercase}.route-head h2{margin:10px 0 0;font-size:42px;line-height:.92;letter-spacing:-.07em}.action{border:1.5px solid #11100e;background:rgba(255,255,255,.44)}.action h3{margin:0;padding:10px 12px;color:#fff;background:#11100e;font-size:12px;letter-spacing:.12em;text-transform:uppercase}.action p{margin:0;padding:13px 14px;font-size:14px;line-height:1.55}.prompt-section{margin-top:20px}.prompt-title{display:inline-flex;padding:7px 10px;color:#fff;background:#f22836;font-size:12px;font-weight:1000;letter-spacing:.12em;text-transform:uppercase}.prompt{margin-top:8px;padding:16px;border:2px solid #11100e;background:#161513;color:rgba(255,255,255,.86);font-family:"SF Mono","Menlo",monospace;font-size:11px;line-height:1.58;white-space:pre-wrap}.stamp{margin-top:20px;margin-left:auto;width:126px;height:78px;display:grid;place-items:center;border:2px solid #f22836;color:#f22836;font-size:20px;line-height:.9;font-weight:1000;text-align:center;transform:rotate(-3deg);background:rgba(245,239,227,.66)}.foot{margin-top:26px;padding-top:14px;display:flex;justify-content:space-between;border-top:2px solid #11100e;color:#746b60;font-size:10px;font-weight:950;letter-spacing:.12em;text-transform:uppercase}
"""


CARD_TEMPLATE = Template(
    """<!doctype html><html><head><meta charset="utf-8"><style>$css</style></head><body>$body</body></html>"""
)


def verdict_html(data: dict[str, Any]) -> str:
    preserve = as_list(data.get("preserve"))
    fix = as_list(data.get("fix_focus"))
    rows = [
        ("主病因", data.get("main_disease", "")),
        ("先别动", "、".join(preserve[:4])),
        ("重点修", "、".join(fix[:4])),
    ]
    extra = "".join(f'<div class="row"><b>{esc(k)}</b><span>{esc(v)}</span></div>' for k, v in rows if v)
    warning = data.get("misdiagnosis_warning", "")
    return f"""
    <article class="card"><div class="inner">
      <header class="top"><div><div class="brand">AI BAD IMAGE DIAGNOSIS</div><div class="card-title">01 / 坏图判决</div></div><div class="case">{esc(data.get('case_id','CASE'))}</div></header>
      <div class="tagline">主治结论</div>
      <h1 class="disease">{esc(data.get('diagnosis_name','未命名诊断'))}</h1>
      <div class="verdict">{esc(data.get('verdict','这张图的问题还没有被明确命名。'))}</div>
      <p class="subline">{esc(data.get('verdict_detail') or data.get('summary') or '')}</p>
      <div class="meta-row"><div class="meta"><span class="label">Image Task</span><span class="value">{esc(data.get('image_task','未说明用途'))}</span></div><div class="meta"><span class="label">Severity</span><span class="value">{esc(data.get('severity','待判断'))}</span></div></div>
      <section class="priority">{extra}</section>
      {f'<div class="warning"><b>误诊</b><span>{esc(warning)}</span></div>' if warning else ''}
      <footer class="foot"><span>VISUAL VERDICT</span><span>REPORT 01</span></footer>
    </div></article>
    """


def evidence_html(data: dict[str, Any]) -> str:
    image_path = data.get("image_path", "")
    points = data.get("evidence_points") or []
    if not isinstance(points, list):
        points = []
    pins = evidence_pins(points)
    items = evidence_items(points)
    if not items:
        items = list_rows(as_list(data.get("evidence")))
    image_block = ""
    if image_path and Path(image_path).exists():
        image_block = f'<div class="image-frame"><img src="file://{esc(image_path)}" alt="source image">{pins}</div>'
    else:
        image_block = '<div class="image-frame" style="height:360px;display:grid;place-items:center;font-weight:1000;">NO SOURCE IMAGE</div>'
    return f"""
    <article class="card"><div class="inner">
      <header class="top"><div><div class="brand">VISIBLE PROOF</div><div class="card-title">02 / 图上证据</div></div><div class="case">SCAN</div></header>
      {image_block}
      <section class="evidence-list">{items}</section>
      <footer class="foot"><span>ORIGINAL RATIO KEPT</span><span>REPORT 02</span></footer>
    </div></article>
    """


def execution_html(data: dict[str, Any]) -> str:
    actions = action_rows(data.get("actions"))
    if not actions:
        actions = action_rows(
            [
                {"title": "KEEP / 保留", "body": "、".join(as_list(data.get("preserve"))[:4])},
                {"title": "TREAT / 重点修", "body": "、".join(as_list(data.get("fix_focus"))[:4])},
                {"title": "MANUAL / 后期", "body": data.get("manual_production", "")},
            ]
        )
    prompt_display = data.get("prompt_display", "summary")
    i2i = data.get("image_to_image_prompt") or ""
    t2i = data.get("text_to_image_prompt") or ""
    if prompt_display != "full":
        i2i = data.get("image_to_image_prompt_summary") or i2i[:260]
        t2i = data.get("text_to_image_prompt_summary") or t2i[:260]
    prompt_blocks = ""
    if i2i:
        prompt_blocks += f'<section class="prompt-section"><div class="prompt-title">图生图 Prompt</div><div class="prompt">{esc(i2i)}</div></section>'
    if t2i:
        prompt_blocks += f'<section class="prompt-section"><div class="prompt-title">文生图 Prompt</div><div class="prompt">{esc(t2i)}</div></section>'
    notes = data.get("usage_notes") or data.get("review_standard") or ""
    return f"""
    <article class="card"><div class="inner">
      <header class="top"><div><div class="brand">ACTIONABLE REPAIR</div><div class="card-title">03 / 改图路径</div></div><div class="case">FIX</div></header>
      <section class="route-head"><div class="small">Recommended Route</div><h2>{esc(data.get('route','先确定修复路径'))}</h2></section>
      <section class="action-list">{actions}</section>
      {prompt_blocks}
      {f'<div class="warning"><b>注意</b><span>{esc(notes)}</span></div>' if notes else ''}
      <div class="stamp">建议<br>复诊</div>
      <footer class="foot"><span>REPAIR PLAN</span><span>REPORT 03</span></footer>
    </div></article>
    """


def render_card(chrome: str, html_text: str, out_path: Path, height: int) -> None:
    with tempfile.TemporaryDirectory() as temp_dir:
        html_path = Path(temp_dir) / "card.html"
        raw_path = Path(temp_dir) / "raw.png"
        html_path.write_text(html_text, encoding="utf-8")
        cmd = [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--window-size={CARD_WIDTH},{height}",
            f"--screenshot={raw_path}",
            html_path.as_uri(),
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        crop_path = Path(temp_dir) / "cropped.png"
        crop_screenshot_to_card(raw_path, crop_path)
        size = image_size(str(crop_path))
        if size:
            width, raw_height = size
            scaled_height = int(raw_height * SHOT_WIDTH / width)
            with Image.open(crop_path).convert("RGB") as cropped:
                resized = cropped.resize((SHOT_WIDTH, scaled_height), Image.Resampling.LANCZOS)
                resized.save(out_path)
        else:
            shutil.copyfile(crop_path, out_path)


def crop_screenshot_to_card(raw_path: Path, out_path: Path) -> None:
    """Crop Chrome viewport screenshot to the rendered card instead of the whole viewport."""
    image = Image.open(raw_path).convert("RGB")
    width, height = image.size
    # Chrome screenshots include the body background below the card when the
    # guessed viewport is taller than the content. Use the bottom-right pixel as
    # background and find the last row that meaningfully differs from it.
    bg = image.getpixel((width - 1, height - 1))

    def is_diff(pixel: tuple[int, int, int], tolerance: int = 8) -> bool:
        return any(abs(pixel[i] - bg[i]) > tolerance for i in range(3))

    bottom = height - 1
    for y in range(height - 1, -1, -1):
        diff_count = 0
        for x in range(width):
            if is_diff(image.getpixel((x, y))):
                diff_count += 1
                if diff_count > 4:
                    bottom = y
                    break
        if diff_count > 4:
            break

    cropped = image.crop((0, 0, width, min(height, bottom + 1)))
    cropped.save(out_path)


def estimate_heights(data: dict[str, Any]) -> tuple[int, int, int]:
    verdict_text = " ".join(
        str(data.get(k, ""))
        for k in ["diagnosis_name", "verdict", "summary", "main_disease", "misdiagnosis_warning"]
    )
    h1 = max(930, 720 + len(verdict_text) * 1.2)

    size = image_size(data.get("image_path"))
    image_h = 360
    if size:
        w, h = size
        image_h = int((CARD_WIDTH - 60) * h / w)
    evidence_count = len(data.get("evidence_points") or as_list(data.get("evidence")))
    h2 = 320 + image_h + evidence_count * 72

    prompt_len = len(str(data.get("image_to_image_prompt", ""))) + len(str(data.get("text_to_image_prompt", "")))
    action_count = len(data.get("actions") or []) or 3
    prompt_height = prompt_len * 1.45 if data.get("prompt_display") == "full" else min(260, prompt_len * 0.35)
    h3 = 620 + action_count * 94 + prompt_height
    return int(h1), int(max(760, h2)), int(max(980, h3))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("payload", help="Path to visual diagnosis JSON payload.")
    parser.add_argument("--out-dir", default=None, help="Output directory. Defaults to payload directory.")
    parser.add_argument("--prefix", default=None, help="Output filename prefix.")
    args = parser.parse_args()

    payload_path = Path(args.payload).expanduser().resolve()
    data = json.loads(payload_path.read_text(encoding="utf-8"))
    image_path_value = data.get("image_path")
    if image_path_value:
        image_path = Path(str(image_path_value)).expanduser()
        if not image_path.is_absolute():
            image_path = (payload_path.parent / image_path).resolve()
        data["image_path"] = str(image_path)
    out_dir = Path(args.out_dir).expanduser().resolve() if args.out_dir else payload_path.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    prefix = args.prefix or slug(data.get("case_id", payload_path.stem))
    chrome = find_chrome()

    cards = [
        ("01-verdict", verdict_html(data)),
        ("02-evidence", evidence_html(data)),
        ("03-execution", execution_html(data)),
    ]
    heights = estimate_heights(data)
    outputs = []
    for (suffix, body), height in zip(cards, heights):
        html_text = CARD_TEMPLATE.substitute(css=CSS, body=body)
        out_path = out_dir / f"{prefix}-{suffix}.png"
        render_card(chrome, html_text, out_path, height)
        outputs.append(str(out_path))

    print("\n".join(outputs))


if __name__ == "__main__":
    main()
