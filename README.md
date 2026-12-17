# 財經研究與學習 LLM Wiki

參考 Andrej Karpathy 的 LLM Wiki 模式建立的知識庫，收錄台股研究、財務報告、金融制度專題與課程教材。使用者負責提供資料與提問，AI 依照 `AGENTS.md` 的規則，把每份新資料整合進互相連結的 wiki 頁面，並維護目錄與更新紀錄。

- 規則檔：[AGENTS.md](AGENTS.md)
- 網站：https://cachuanho.github.io/stock-research-wiki/

## 功能

| 功能 | 怎麼用 |
|---|---|
| 新增資料 | 對 AI 說：「請先讀 AGENTS.md，然後 ingest 這份資料」，可以是新聞、財報、PDF 報告或上課講義 |
| 補上市場數據 | 對 AI 說：「更新 2330 的數據」，或自己執行 `python scripts/fetch_twse.py 2330` |
| 自動檢查 | `python scripts/lint_wiki.py`；推送到 GitHub 時也會自動執行 |
| 發布到網站 | `python scripts/publish.py "ingest: 說明"`，約 1 分鐘後網站更新 |
| 搜尋 | 網站右上角搜尋框 |

所有程式只需要 Python 3（不用安裝其他套件）。

## 第一次設定（Windows，只需要做一次）

1. 安裝 [Git for Windows](https://git-scm.com/download/win) 與 [Python](https://www.python.org/downloads/)（安裝 Python 時勾選「Add python.exe to PATH」）。
2. 打開「命令提示字元」，下載這個 repo：
   ```
   git clone https://github.com/cachuanho/stock-research-wiki.git
   cd stock-research-wiki
   ```
3. 設定提交者名稱（換成你的資料）：
   ```
   git config user.name "你的名字"
   git config user.email "你的 GitHub email"
   ```
4. 第一次執行 `publish.py` 推送時，會跳出 GitHub 登入視窗，登入一次即可。

之後讓 AI 工具（Claude Code、Codex 等）在這個資料夾裡工作，它就能照 AGENTS.md 自己抓數據、檢查、發布。

## 資料夾

- `raw/`：原始資料（唯讀）
- `wiki/`：AI 維護的 wiki（入口：`wiki/index.md`）
- `data/`：最新市場數據（程式產生）
- `scripts/`：抓數據、檢查、發布的程式
- `index.html`：網站閱讀器

市場數據來自臺灣證券交易所公開資料。本站為個人研究筆記，不構成任何投資建議。
