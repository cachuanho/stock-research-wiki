"""從臺灣證券交易所（TWSE）公開資料抓取個股數據。

用法（在專案根目錄執行）：
    python scripts/fetch_twse.py 2330
    python scripts/fetch_twse.py 2330 2382 2317

每檔股票會產生兩個檔案：
    raw/YYYY-MM-DD-twse-<代號>.md   原始資料快照（依 AGENTS.md，之後不可修改）
    data/<代號>.json                最新數據（網站個股頁上方的「市場數據」卡片會讀取它）

只使用 Python 標準函式庫，不需要另外安裝套件。
資料來源：
    個股日成交資訊   https://www.twse.com.tw/exchangeReport/STOCK_DAY
    三大法人買賣超   https://www.twse.com.tw/rwd/zh/fund/T86
    上市公司月營收   https://openapi.twse.com.tw/v1/opendata/t187ap05_L
"""

import json
import sys
import time
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "raw"
DATA_DIR = ROOT / "data"
MONTHS_OF_HISTORY = 4          # 抓 4 個月日資料（約 80 個交易日），足夠計算 60 日均線與 MACD
REQUEST_PAUSE = 5              # 證交所有頻率限制，每次請求間隔 5 秒
FOREIGN_DAYS = 5               # 外資買賣超統計天數
HEADERS = {"User-Agent": "Mozilla/5.0 (stock-research-wiki)"}


# ---------- 網路與格式工具 ----------

def get_json(url, retries=4):
    """抓 JSON；被證交所限流（常見為 307 轉址或非 JSON 回應）時，等待後重試"""
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=30) as res:
                data = json.loads(res.read().decode("utf-8"))
            time.sleep(REQUEST_PAUSE)
            return data
        except (urllib.error.URLError, json.JSONDecodeError, TimeoutError) as e:
            if attempt == retries:
                raise
            wait = 30 * attempt
            print(f"  請求被拒或逾時（{e}），{wait} 秒後重試…")
            time.sleep(wait)


def num(text):
    """'2,280.00' → 2280.0；'--' 或空白 → None"""
    text = str(text).replace(",", "").replace("+", "").strip()
    try:
        return float(text)
    except ValueError:
        return None


def roc_to_iso(roc):
    """'115/12/01' → '2026-12-01'"""
    y, m, d = roc.split("/")
    return f"{int(y) + 1911:04d}-{int(m):02d}-{int(d):02d}"


def months_back(today, n):
    """回傳最近 n 個月每月 1 號的 YYYYMMDD 字串（由舊到新）"""
    out = []
    y, m = today.year, today.month
    for _ in range(n):
        out.append(f"{y:04d}{m:02d}01")
        m -= 1
        if m == 0:
            y, m = y - 1, 12
    return list(reversed(out))


def r2(x):
    return None if x is None else round(x, 2)


# ---------- 技術指標 ----------

def sma(values, n):
    return sum(values[-n:]) / n if len(values) >= n else None


def ema_series(values, n):
    k = 2 / (n + 1)
    out = [values[0]]
    for v in values[1:]:
        out.append(v * k + out[-1] * (1 - k))
    return out


def macd(closes):
    """MACD(12, 26, 9)：回傳 DIF、MACD 訊號線、柱狀體"""
    if len(closes) < 35:
        return None, None, None
    dif = [a - b for a, b in zip(ema_series(closes, 12), ema_series(closes, 26))]
    signal = ema_series(dif, 9)
    return dif[-1], signal[-1], dif[-1] - signal[-1]


def kd(highs, lows, closes, n=9):
    """台股常用 KD(9,3,3)：K、D 初始值 50"""
    if len(closes) < n:
        return None, None
    k = d = 50.0
    for i in range(n - 1, len(closes)):
        hi, lo = max(highs[i - n + 1:i + 1]), min(lows[i - n + 1:i + 1])
        rsv = 50.0 if hi == lo else (closes[i] - lo) / (hi - lo) * 100
        k = k * 2 / 3 + rsv / 3
        d = d * 2 / 3 + k / 3
    return k, d


# ---------- 抓資料 ----------

def fetch_daily(code, today):
    rows = []
    for ym in months_back(today, MONTHS_OF_HISTORY):
        url = f"https://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date={ym}&stockNo={code}"
        data = get_json(url)
        if data.get("stat") != "OK":
            continue
        for r in data["data"]:
            close = num(r[6])
            if close is None:          # 停牌或無成交
                continue
            rows.append({"date": roc_to_iso(r[0]), "open": num(r[3]), "high": num(r[4]),
                         "low": num(r[5]), "close": close, "volume": num(r[1])})
    rows.sort(key=lambda x: x["date"])
    return rows


def fetch_foreign(code, trade_dates):
    """最近 FOREIGN_DAYS 個交易日的外資（不含外資自營商）買賣超股數"""
    result = []
    for d in trade_dates[-FOREIGN_DAYS:]:
        url = f"https://www.twse.com.tw/rwd/zh/fund/T86?date={d.replace('-', '')}&selectType=ALL&response=json"
        data = get_json(url)
        if data.get("stat") != "OK":
            continue
        fields = data["fields"]
        col = fields.index("外陸資買賣超股數(不含外資自營商)")
        for r in data["data"]:
            if r[0].strip() == code:
                result.append({"date": d, "net_shares": num(r[col])})
                break
    return result


_revenue_cache = None


def fetch_revenue(code):
    global _revenue_cache
    if _revenue_cache is None:
        _revenue_cache = get_json("https://openapi.twse.com.tw/v1/opendata/t187ap05_L")
    for r in _revenue_cache:
        if r.get("公司代號") == code:
            ym = r["資料年月"]                       # 民國年月，例如 11511
            return {
                "month": f"{int(ym[:-2]) + 1911}-{ym[-2:]}",
                "name": r["公司名稱"].strip(),
                "revenue_thousand": num(r["營業收入-當月營收"]),
                "mom_pct": r2(num(r["營業收入-上月比較增減(%)"])),
                "yoy_pct": r2(num(r["營業收入-去年同月增減(%)"])),
                "ytd_yoy_pct": r2(num(r["累計營業收入-前期比較增減(%)"])),
                "note": r.get("備註", "").strip(),
            }
    return None


# ---------- 組合與輸出 ----------

def build(code, today):
    daily = fetch_daily(code, today)
    if not daily:
        raise RuntimeError(f"{code}：查不到日成交資料，請確認股票代號（目前只支援上市股票）")
    closes = [r["close"] for r in daily]
    highs = [r["high"] for r in daily]
    lows = [r["low"] for r in daily]
    last = daily[-1]
    prev = daily[-2] if len(daily) > 1 else None
    dif, signal, hist = macd(closes)
    k, d = kd(highs, lows, closes)
    recent = daily[-60:]
    peak = max(recent, key=lambda r: r["high"])
    try:
        foreign = fetch_foreign(code, [r["date"] for r in daily])
    except Exception as e:  # 外資資料失敗不影響其他數據
        print(f"  外資買賣超抓取失敗：{e}")
        foreign = []
    try:
        revenue = fetch_revenue(code)
    except Exception as e:
        print(f"  月營收抓取失敗：{e}")
        revenue = None

    return {
        "code": code,
        "name": revenue["name"] if revenue else code,
        "as_of": last["date"],
        "fetched": today.isoformat(),
        "price": {
            "close": last["close"],
            "change": r2(last["close"] - prev["close"]) if prev else None,
            "ma20": r2(sma(closes, 20)),
            "ma60": r2(sma(closes, 60)),
            "high_60d": peak["high"],
            "high_60d_date": peak["date"],
        },
        "indicators": {
            "k": r2(k), "d": r2(d),
            "macd_dif": r2(dif), "macd_signal": r2(signal), "macd_hist": r2(hist),
        },
        "foreign": {
            "days": len(foreign),
            "net_lots": round(sum(x["net_shares"] for x in foreign) / 1000) if foreign else None,
            "daily": [{"date": x["date"], "net_lots": round(x["net_shares"] / 1000)} for x in foreign],
        },
        "revenue": revenue,
        "raw_file": f"raw/{today.isoformat()}-twse-{code}.md",
    }


def fmt(x, unit=""):
    if x is None:
        return "無資料"
    if isinstance(x, float) and x.is_integer():
        x = int(x)
    return f"{x:,}{unit}"


def to_markdown(s):
    p, i, f, rv = s["price"], s["indicators"], s["foreign"], s["revenue"]
    lines = [
        f"# 證交所數據快照：{s['name']}（{s['code']}）",
        "",
        f"- 抓取日期：{s['fetched']}",
        f"- 資料日期：{s['as_of']}（最後一個交易日）",
        "- 來源：臺灣證券交易所公開資料（STOCK_DAY、T86、t187ap05_L），由 scripts/fetch_twse.py 自動產生",
        "",
        "---",
        "",
        "## 股價與均線",
        "",
        f"- 收盤價：{fmt(p['close'])} 元（漲跌 {fmt(p['change'])}）",
        f"- 月線（20 日均線）：{fmt(p['ma20'])}",
        f"- 季線（60 日均線）：{fmt(p['ma60'])}",
        f"- 近 60 個交易日最高價（前波高點參考）：{fmt(p['high_60d'])}（{p['high_60d_date']}）",
        "",
        "## 技術指標",
        "",
        f"- KD(9,3,3)：K = {fmt(i['k'])}，D = {fmt(i['d'])}",
        f"- MACD(12,26,9)：DIF = {fmt(i['macd_dif'])}，訊號線 = {fmt(i['macd_signal'])}，柱狀體 = {fmt(i['macd_hist'])}",
        "",
        "## 外資買賣超（不含外資自營商）",
        "",
        f"- 近 {f['days']} 個交易日合計：{fmt(f['net_lots'])} 張",
    ]
    lines += [f"  - {x['date']}：{fmt(x['net_lots'])} 張" for x in f["daily"]]
    lines += ["", "## 月營收", ""]
    if rv:
        lines += [
            f"- 資料月份：{rv['month']}",
            f"- 當月營收：{fmt(rv['revenue_thousand'])} 千元",
            f"- 月增率：{fmt(rv['mom_pct'], '%')}；年增率：{fmt(rv['yoy_pct'], '%')}",
            f"- 累計營收年增率：{fmt(rv['ytd_yoy_pct'], '%')}",
            f"- 公司說明：{rv['note'] or '無'}",
        ]
    else:
        lines.append("- 查無月營收資料")
    lines += ["", "> 指標由收盤價自行計算，可能與看盤軟體有些微差異。"]
    return "\n".join(lines) + "\n"


def main(codes):
    if not codes:
        print(__doc__)
        sys.exit(1)
    RAW_DIR.mkdir(exist_ok=True)
    DATA_DIR.mkdir(exist_ok=True)
    today = date.today()
    for code in codes:
        print(f"抓取 {code} …（證交所有頻率限制，約需 1～3 分鐘）")
        snap = build(code, today)
        raw_path = ROOT / snap["raw_file"]
        if raw_path.exists():
            print(f"  {snap['raw_file']} 已存在，依規則不覆蓋原始資料")
        else:
            raw_path.write_text(to_markdown(snap), encoding="utf-8")
            print(f"  已寫入 {snap['raw_file']}")
        (DATA_DIR / f"{code}.json").write_text(
            json.dumps(snap, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"  已更新 data/{code}.json（資料日期 {snap['as_of']}）")


if __name__ == "__main__":
    main(sys.argv[1:])
