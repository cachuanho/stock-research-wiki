---
title: 不動產 RWA
type: topic
tags: [RWA, 不動產, 金融制度]
created: 2026-12-17
updated: 2026-12-17
sources: 1
---

## 主題概述

不動產 RWA 是把實體房地產的經濟權益（租金、增值、債權）做成代幣，讓投資人以小額參與。關鍵不在「代幣」本身，而在**代幣代表什麼法律權利**，以及**誰來管理底層房屋**（[來源](../sources/2026-12-17-real-estate-rwa-report.md)，第 21 頁）。

三國的共同做法是先用法律實體（LLC、SPV、信託）持有房屋，再把該實體的權益代幣化，投資人通常**不會直接登記為房屋所有權人**（[來源](../sources/2026-12-17-real-estate-rwa-report.md)，第 10、33、45 頁）。

## 重點整理

### 三國模式比較

| 面向 | 美國 | 西班牙 | 日本 |
|---|---|---|---|
| 持有架構 | [LLC／Series LLC](../concepts/spv-llc.md) | SPV（有限責任公司 SL） | 信託 |
| 代幣代表 | LLC 會員權益、股權或債權 | 參與型貸款債權；2025 年底起也有代幣化公司債 | 信託的一般受益權（[不動產 ST](../concepts/real-estate-st.md)） |
| 監管方式 | 依 [Howey Test](../concepts/howey-test.md) 認定，多採 Reg D／Reg S 豁免 | 無專法，依權利性質適用 Law 6/2023、MiFID II、MiCA | 納入《金融商品交易法》，由證券商募集 |
| 案例 | [RealT](../entities/realt.md)、[Lofty](../entities/lofty.md) | [Reental](../entities/reental.md) | [Kenedix](../entities/kenedix.md) |
| 次級市場 | 平台內交易 | 白名單轉讓，流動性有限 | START（不是所有商品都能交易） |

資料來源：[來源](../sources/2026-12-17-real-estate-rwa-report.md)，第 9–16、27–33、45–49 頁。

### 美國
- 市場規模：住宅不動產約 61.75 兆美元、商業不動產約 22.85 兆美元（2026 Q2）（[來源](../sources/2026-12-17-real-estate-rwa-report.md)，第 2 頁）。
- 住宅自有率 65.5%，租賃住宅空置率 7.6%（美國人口普查局 2026 Q3）（[來源](../sources/2026-12-17-real-estate-rwa-report.md)，第 3 頁）。
- 監管機關包括 SEC、州證券主管機關、FinCEN、IRS。報告認為不動產 RWA「並非處於法律真空」，而是受證券法、反洗錢法、稅法多重規範（[來源](../sources/2026-12-17-real-estate-rwa-report.md)，第 6 頁）。
- 2026 年 SEC 新指引將數位資產分為五類：數位商品、數位收藏品、數位工具、穩定幣、數位證券。代表 LLC 會員權益的不動產代幣可能被歸為數位證券（[來源](../sources/2026-12-17-real-estate-rwa-report.md)，第 8 頁）。

### 西班牙
- 私人出租住宅 2007–2025 年成長約 90%，總量約 330 萬戶，反映青年購屋門檻高（[來源](../sources/2026-12-17-real-estate-rwa-report.md)，第 24 頁）。
- 監管機關為 CNMV（國內）與 ESMA（歐盟）；Law 6/2023 承認分散式帳本可作為證券登記載體（[來源](../sources/2026-12-17-real-estate-rwa-report.md)，第 26–27 頁）。
- 透過參與型貸款，代幣轉讓時不必每次重新辦理公證（[來源](../sources/2026-12-17-real-estate-rwa-report.md)，第 28 頁）。
- 稅務：利息與收益分配視為動產資本所得，稅率約 19%–28%（[來源](../sources/2026-12-17-real-estate-rwa-report.md)，第 29 頁）。

### 日本
- 2023 年出租住宅約 1,946 萬戶，其中民營約 1,568 萬戶（80.6%）（[來源](../sources/2026-12-17-real-estate-rwa-report.md)，第 44 頁）。
- 發展順序：2020 年 5 月法律定位 → 2021 年 8 月首筆不動產 ST → 2023 年 12 月 ODX 的 START 開始次級交易 → 2025 年底累計約 2,600 億日圓（[來源](../sources/2026-12-17-real-estate-rwa-report.md)，第 46 頁）。
- 報告結論：使用區塊鏈不會讓商品脫離證券法（[來源](../sources/2026-12-17-real-estate-rwa-report.md)，第 48 頁）。

### 共同風險
- **底層資產**：空置、維修、房價下跌、地區經濟衰退（[來源](../sources/2026-12-17-real-estate-rwa-report.md)，第 18 頁）。
- **法律與平台**：權利受發行文件限制、平台停止營運、資訊不對稱、監管處分（[來源](../sources/2026-12-17-real-estate-rwa-report.md)，第 19 頁）。
- **流動性**：可以轉讓不等於有人承接（[來源](../sources/2026-12-17-real-estate-rwa-report.md)，第 38、49 頁）。

## 與台灣的關聯

- **現況**：已有《不動產證券化條例》（REITs／REATs），但多集中於大型商辦與百貨；STO 募資上限 3,000 萬元且限專業投資人，尚無住宅 RWA 落地案例；金管會與集保的代幣化小組在 2024–2025 年完成債券與基金的 POC（[來源](../sources/2026-12-17-real-estate-rwa-report.md)，第 40 頁）。
- **報告建議**（屬作者觀點）：
  - 明確界定代幣代表的法律權利，建立發行、交易與揭露規範（第 21 頁）。
  - 由銀行與信託業擔任受託保管機構，串接集保結算所（第 41 頁）。
  - 強制獨立估價、揭露租金收入、修繕支出與空置率（第 41 頁）。
  - 優先從包租代管社宅、都更長租公寓等小規模試辦（第 42 頁）。
  - 分三階段推進：先建立資料與信託架構，再測試分配，最後才開放次級市場（第 63 頁）。
- 報告也提醒：美國的 LLC 制度不能直接照搬到台灣（[來源](../sources/2026-12-17-real-estate-rwa-report.md)，第 20 頁）。

## 矛盾與待查

- 報告內的 2026 年事件（RealT 清算、Lofty 遭指控、SEC 新指引）尚未以其他來源交叉查證。
- 日本「市場累計發行約 2,600 億日圓」（第 46 頁）與 Kenedix「相關底層資產規模約 2,609 億日圓」（第 53 頁）數字接近，但衡量範圍不同（全市場發行額 vs. 單一集團資產規模），引用時不可混用。
- 台灣 STO 現行法規細節（募資上限、投資人資格）需以金管會最新公告確認。
- 尚無台股上市公司與此主題的連結；可補充國內銀行、信託業或集保相關新聞。

## 相關頁面

- 概念：[RWA 與資產代幣化](../concepts/rwa.md)、[證券型代幣 STO](../concepts/sto.md)、[Howey Test](../concepts/howey-test.md)、[SPV 與 LLC](../concepts/spv-llc.md)、[REITs](../concepts/reits.md)、[不動產 ST](../concepts/real-estate-st.md)、[NOI 與資本化率](../concepts/noi-cap-rate.md)
- 實體：[RealT](../entities/realt.md)、[Lofty](../entities/lofty.md)、[Reental](../entities/reental.md)、[Kenedix](../entities/kenedix.md)

## 來源

1. [2026-12-17 不動產 RWA 期末報告（第五組）](../sources/2026-12-17-real-estate-rwa-report.md)
