#!/usr/bin/env python3
"""从会话归档提取用户发言（## 👤 你 段落），供 A3 分析用。"""
import os, re, sys, json

ROOT = "/Users/andybao/.agents/sessions-export"
DIRS = ["Visionacademy-va-public-quiz", "Visionacademy-kongming", "Visionacademy-practice"]

def extract_user_msgs(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    # 会话头部信息
    m_title = re.search(r"^# (.+)$", text, re.M)
    m_time = re.search(r"^> 时间：(.+)$", text, re.M)
    m_stat = re.search(r"^> 统计：(.+)$", text, re.M)
    msgs = []
    # 按 ## 标题切分
    parts = re.split(r"^## ", text, flags=re.M)
    for p in parts:
        if p.startswith("👤 你"):
            header_end = p.find("\n")
            stamp = p[:header_end]
            body = p[header_end+1:]
            # 去掉尾部 --- 分隔
            body = re.sub(r"\n-{3,}\s*$", "", body).strip()
            if body:
                msgs.append((stamp, body))
    return {
        "title": m_title.group(1) if m_title else "",
        "time": m_time.group(1) if m_time else "",
        "stat": m_stat.group(1) if m_stat else "",
        "msgs": msgs,
    }

out_dir = sys.argv[1] if len(sys.argv) > 1 else "/tmp/a3_extract"
os.makedirs(out_dir, exist_ok=True)
for d in DIRS:
    pdir = os.path.join(ROOT, d)
    files = sorted(f for f in os.listdir(pdir) if f.endswith(".md"))
    lines = [f"===== 项目 {d} · {len(files)} 个会话 ====="]
    for fn in files:
        info = extract_user_msgs(os.path.join(pdir, fn))
        n = len(info["msgs"])
        if n == 0:
            continue
        lines.append(f"\n##### FILE: {d}/{fn}")
        lines.append(f"##### STAT: {info['stat']}")
        for stamp, body in info["msgs"]:
            # 截断超长单条（保留前 1500 字）
            if len(body) > 1500:
                body = body[:1500] + f"\n…[截断，原长{len(body)}字]"
            lines.append(f"-- {stamp}")
            lines.append(body)
    out = os.path.join(out_dir, f"{d}.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(out, os.path.getsize(out), "bytes")
