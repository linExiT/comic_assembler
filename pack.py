#!/usr/bin/env python3
# 可选工具：把本地 MiSans 子集填回「无字体开发基线」，生成发布版与 index.html。
# 用法：把 MiSans-3500.woff2 放在本脚本同目录（不要上传仓库），运行  python3 pack.py
# 只改三处：字体 data、标题、品牌；其余代码与基线完全一致。
import base64
from pathlib import Path

here = Path(__file__).resolve().parent
base = here / "漫画拼版台-二期-base.html"
font = here / "MiSans-3500.woff2"
out_pub = here / "漫画拼版台-二期-v0.2.0.html"
out_index = here / "index.html"

if not font.exists():
    raise SystemExit("找不到 MiSans-3500.woff2，请先把它放到本脚本同目录（本地文件，不要上传仓库）")

s = base.read_text(encoding="utf-8")
b64 = base64.b64encode(font.read_bytes()).decode("ascii")
old = "  {id:'embSans',name:'内嵌·MiSans 3500',family:'MiSans',cat:'对白',data:''},"
assert s.count(old) == 1, "基线里没找到唯一的字体位，请检查是否改过 EMBEDDED_FONTS"
s = s.replace(old, "  {id:'embSans',name:'内嵌·MiSans 3500',family:'MiSans',cat:'对白',data:'" + b64 + "'},")
s = s.replace(
    "<title>漫画拼版台 · 二期 v0.2.0-base（无字体基线）</title>",
    "<title>漫画拼版台 · 二期 v0.2.0</title>",
)
s = s.replace(
    "<small>二期 v0.2.0-base · 无字体基线 · 嵌字 · 选图 → 拼版 → 定稿 → 导出</small>",
    "<small>二期 v0.2.0 · 嵌字 · 选图 → 拼版 → 定稿 → 导出</small>",
)
for p in (out_pub, out_index):
    p.write_text(s, encoding="utf-8")
    print("已生成", p.name, p.stat().st_size, "字节")
