"""wiki 健康檢查：用程式檢查 AGENTS.md 的格式規則，不只靠 AI 自律。

用法（在專案根目錄執行）：
    python scripts/lint_wiki.py

檢查項目：
    [錯誤] frontmatter 缺欄位、type 或 stance 不合法、日期格式錯誤
    [錯誤] 檔名不符規則（只能用小寫英文、數字、連字號）
    [錯誤] 失效連結（連到不存在的檔案）
    [錯誤] 頁面沒有列在 wiki/index.md
    [錯誤] log.md 標題格式不符
    [錯誤] Obsidian 的 [[雙括號]] 連結
    [警告] 孤立頁面（除了總目錄外，沒有任何頁面連到它）
    [警告] 個股或產業頁缺少 AGENTS.md 規定的區塊
    [提示] 「待補充」項目數量

有任何「錯誤」時結束代碼為 1，GitHub Actions 會因此標示失敗。
只使用 Python 標準函式庫。
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki"

TYPES = {"source", "company", "industry", "topic", "course", "entity", "concept", "analysis", "overview", "index", "log"}
SOURCE_TYPES = {"新聞", "研究報告", "財務報告", "課程教材", "課堂報告", "市場數據", "研究筆記"}
STANCES = {"偏多", "中性", "偏空"}
REQUIRED = ["title", "type", "created", "updated"]
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*\.md$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
LOG_RE = re.compile(r"^## \[\d{4}-\d{2}-\d{2}\] (init|ingest|query|lint|schema) \| .+$")
SECTIONS = {
    "company": ["一句話結論", "基本面與產業催化劑", "技術面與籌碼觀察", "風險提示",
                "後續追蹤清單", "矛盾與待查", "相關頁面", "來源"],
    "industry": ["產業概況", "關鍵趨勢", "相關個股", "矛盾與待查", "來源"],
    "topic": ["主題概述", "重點整理", "與台灣的關聯", "矛盾與待查", "相關頁面", "來源"],
    "course": ["課程資訊", "單元與教材", "核心概念", "待補充與疑問", "來源"],
    "entity": ["基本資料", "重點事實", "相關頁面", "來源"],
    "concept": ["定義", "在本 wiki 中的意義", "相關頁面", "來源"],
    "source": ["資料基本資訊", "重點摘要", "影響的 wiki 頁面"],
    "analysis": ["問題", "結論", "分析過程", "引用頁面"],
}

errors, warnings = [], []


def rel(p):
    return p.relative_to(ROOT).as_posix()


def parse_frontmatter(text):
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        return None, text
    meta = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        key, val = line.split(":", 1)
        meta[key.strip()] = re.sub(r"\s+#.*$", "", val).strip()
    return meta, text[m.end():]


def links_in(path, body):
    """回傳 (原始連結, 解析後的絕對路徑)；外部連結與錨點略過"""
    out = []
    for href in LINK_RE.findall(body):
        if re.match(r"^(https?:|mailto:|#)", href):
            continue
        target = (path.parent / unquote(href.split("#")[0])).resolve()
        out.append((href, target))
    return out


def main():
    pages = sorted(p for p in WIKI.rglob("*.md"))
    inbound = {p.resolve(): set() for p in pages}
    pending_total = 0
    index_targets = set()

    for path in pages:
        text = path.read_text(encoding="utf-8")
        name = rel(path)

        if not NAME_RE.match(path.name):
            errors.append(f"{name}：檔名只能用小寫英文、數字與連字號")

        meta, body = parse_frontmatter(text)
        if meta is None:
            errors.append(f"{name}：缺少 frontmatter（檔案開頭的 --- 區塊）")
            meta = {}
        else:
            for key in REQUIRED:
                if not meta.get(key):
                    errors.append(f"{name}：frontmatter 缺少 {key}")
            ptype = meta.get("type", "")
            if ptype and ptype not in TYPES:
                errors.append(f"{name}：type「{ptype}」不合法，只能是 {', '.join(sorted(TYPES))}")
            for key in ("created", "updated"):
                if meta.get(key) and not DATE_RE.match(meta[key]):
                    errors.append(f"{name}：{key} 要用 YYYY-MM-DD 格式")
            if ptype in ("company", "industry"):
                if meta.get("stance") not in STANCES:
                    errors.append(f"{name}：stance 只能是 偏多 / 中性 / 偏空")
            if ptype == "source" and meta.get("source_type") not in SOURCE_TYPES:
                errors.append(f"{name}：source_type 只能是 {' / '.join(sorted(SOURCE_TYPES))}")
            if "tags" in meta and not re.match(r"^\[.*\]$", meta["tags"]):
                errors.append(f"{name}：tags 要用 [標籤一, 標籤二] 格式")
            for section in SECTIONS.get(ptype, []):
                if not re.search(rf"^## {re.escape(section)}\s*$", body, re.M):
                    warnings.append(f"{name}：缺少「## {section}」區塊")

        if "[[" in body:
            errors.append(f"{name}：不可使用 [[雙括號]] 連結，請改用 Markdown 相對路徑")

        for href, target in links_in(path, body):
            if not target.exists():
                errors.append(f"{name}：失效連結 {href}")
            elif target in inbound and target != path.resolve():
                inbound[target].add(path.resolve())
            if path.name == "index.md" and path.parent == WIKI:
                index_targets.add(target)

        pending_total += body.count("待補充")

    # 每頁都要列在總目錄
    for path in pages:
        if path.parent == WIKI and path.name in ("index.md", "log.md"):
            continue
        if path.resolve() not in index_targets:
            errors.append(f"{rel(path)}：沒有列在 wiki/index.md")

    # 孤立頁面：除了總目錄以外，沒有其他頁面連入
    index_path = (WIKI / "index.md").resolve()
    for target, sources in inbound.items():
        p = Path(target)
        if p.parent == WIKI.resolve() and p.name in ("index.md", "log.md", "overview.md"):
            continue
        if not (sources - {index_path}):
            warnings.append(f"{rel(p)}：孤立頁面，除總目錄外沒有頁面連到它")

    # log.md 標題格式
    log = WIKI / "log.md"
    if log.exists():
        _, body = parse_frontmatter(log.read_text(encoding="utf-8"))
        for line in body.splitlines():
            if line.startswith("## ") and not LOG_RE.match(line):
                errors.append(f"wiki/log.md：標題格式錯誤「{line}」，應為 ## [YYYY-MM-DD] 操作 | 標題")

    # 原始資料檔名
    for p in sorted((ROOT / "raw").glob("*")):
        if p.is_file() and not re.match(r"^\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.md$", p.name):
            errors.append(f"{rel(p)}：raw 檔名應為 YYYY-MM-DD-主題關鍵字.md")

    errors[:] = list(dict.fromkeys(errors))
    warnings[:] = list(dict.fromkeys(warnings))
    print(f"檢查 {len(pages)} 個 wiki 頁面\n")
    for e in errors:
        print(f"[錯誤] {e}")
    for w in warnings:
        print(f"[警告] {w}")
    print(f"[提示] 目前共有 {pending_total} 處「待補充」")
    print(f"\n結果：{len(errors)} 個錯誤，{len(warnings)} 個警告")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
