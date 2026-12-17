"""一鍵發布：檢查 → 提交 → 推送到 GitHub，網站約 1 分鐘後自動更新。

用法（在專案根目錄執行）：
    python scripts/publish.py "ingest: 鴻海 AI 伺服器新聞"

流程：
    1. 執行 scripts/lint_wiki.py，有錯誤就停止，不會推送
    2. 檢查 raw/ 裡的既有檔案有沒有被修改或刪除（違反 AGENTS.md 就停止）
    3. git add → git commit → git push

第一次使用前，需要先用 git clone 下載這個 repo，並登入 GitHub（見 README.md）。
只使用 Python 標準函式庫。
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREFIXES = ("init", "ingest", "query", "lint", "schema", "data", "fix")


def run(cmd, check=True):
    print("$ " + " ".join(cmd))
    result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, encoding="utf-8")
    if result.stdout.strip():
        print(result.stdout.rstrip())
    if check and result.returncode != 0:
        print(result.stderr.rstrip())
        sys.exit(f"\n停止：上面的指令失敗。")
    return result


def main():
    if len(sys.argv) < 2 or not sys.argv[1].strip():
        sys.exit('請提供說明，例如：python scripts/publish.py "ingest: 鴻海 AI 伺服器新聞"')
    message = sys.argv[1].strip()
    if not message.split(":")[0].strip() in PREFIXES:
        sys.exit(f"說明要以 {' / '.join(PREFIXES)} 開頭，例如「ingest: 鴻海 AI 伺服器新聞」")

    if not (ROOT / ".git").exists():
        sys.exit("這個資料夾還不是 git repo。請先依 README.md 用 git clone 下載。")

    # 1. 格式檢查
    lint = subprocess.run([sys.executable, "scripts/lint_wiki.py"], cwd=ROOT, encoding="utf-8")
    if lint.returncode != 0:
        sys.exit("\n停止：wiki 檢查有錯誤，請先修正再發布。")

    # 2. raw/ 只能新增，不能修改或刪除
    status = run(["git", "status", "--porcelain", "--", "raw/"], check=False).stdout
    # 新增的檔案（?? 或 A 開頭）可以；其他狀態代表既有檔案被改動
    touched = [line for line in status.splitlines() if not (line.startswith("??") or line.startswith("A"))]
    if touched:
        sys.exit("\n停止：raw/ 的既有檔案被修改或刪除，違反 AGENTS.md：\n" + "\n".join(touched))

    # 3. 提交並推送
    run(["git", "add", "-A"])
    if not run(["git", "status", "--porcelain"], check=False).stdout.strip():
        print("沒有需要發布的變更。")
        return
    run(["git", "commit", "-m", message])
    run(["git", "pull", "--rebase"])
    run(["git", "push"])
    print("\n發布完成。網站約 1 分鐘後更新。")


if __name__ == "__main__":
    main()
