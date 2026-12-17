---
title: 更新紀錄
type: log
created: 2026-11-16
updated: 2026-12-17
---

## [2026-11-16] init | 建立 wiki 架構

- 依 AGENTS.md 建立 `raw/`、`wiki/` 資料夾與 index.md、log.md、overview.md。

## [2026-11-16] ingest | 台積電 CoWoS 與 2 奈米進度

- 原始資料：`raw/2026-11-16-tsmc-cowos-2nm.md`
- 新增：來源摘要頁、台積電 2330、半導體產業、CoWoS、2 奈米製程、均線、MACD
- 更新：總覽、研究總目錄
- 立場：台積電、半導體產業設為「偏多」

## [2026-12-16] schema | 新增數據抓取、自動檢查與一鍵發布

- 新增 `scripts/fetch_twse.py`、`scripts/lint_wiki.py`、`scripts/publish.py` 與 GitHub Actions 檢查。
- 網站新增全文搜尋，以及個股頁的「市場數據」卡片。
- AGENTS.md 新增第 6.4 節（數據抓取）、第 6.5 節（發布），以及禁止事項。

## [2026-12-16] ingest | 證交所數據快照 台積電 2330

- 原始資料：`raw/2026-12-16-twse-2330.md`
- 新增：來源摘要頁、KD 指標
- 更新：台積電 2330、半導體產業、均線、MACD、總覽、研究總目錄
- 補上：月營收、均線價位、前波高點、KD、MACD、外資買賣超
- 矛盾：11 月「股價沿季線墊高、MACD 在零軸之上」的說法已被新數據取代
- 立場：未變更，台積電維持「偏多」，待使用者確認是否改為「中性」

## [2026-12-17] schema | 擴充為財經研究與學習知識庫

- 收錄範圍從台股研究擴充為：台股、財務報告、金融制度與專題、課程教材與報告。
- 新增頁面類型：主題（topics/）、課程（courses/）、實體（entities/）。
- 來源摘要頁新增 source_type 欄位；lint 檢查與網站同步更新，網站名稱改為「財經研究與學習 LLM Wiki」。

## [2026-12-17] ingest | 不動產 RWA 期末報告（第五組）

- 原始資料：`raw/2026-12-17-real-estate-rwa-report.md`（65 頁 PDF 擷取文字）
- 新增：來源摘要、主題頁「不動產 RWA」、實體 4 頁（RealT、Lofty、Reental、Kenedix）、概念 7 頁（RWA、STO、Howey Test、SPV 與 LLC、REITs、不動產 ST、NOI 與資本化率）
- 更新：總覽、研究總目錄
- 待查：報告中的 2026 年事件尚未交叉查證；日本市場規模與 Kenedix 資產規模數字接近但範圍不同
- 立場：主題頁不設立場；個股與產業立場未變更
