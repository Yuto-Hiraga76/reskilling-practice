
import json
import sys
from datetime import datetime, date
from pathlib import Path
from zoneinfo import ZoneInfo


# ① schedule.json を読み込む
def load_schedule():
    file_path = Path(__file__).parent / "schedule.json"

    if not file_path.exists():
        print("エラー：schedule.json が見つかりません。")
        sys.exit(1)

    try:
        with file_path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        print("エラー：schedule.json の形式が正しくありません。")
        sys.exit(1)


# ② 指定した日付の予定だけに絞り込む
def filter_schedule(schedule, target_date):
    return [
        item for item in schedule
        if item["start"][:10] == target_date
    ]


# ③ 予定1件を指定された文字列にする
def format_schedule(item):
    start = datetime.fromisoformat(item["start"])
    end = datetime.fromisoformat(item["end"])

    location = item.get("location") or "（場所なし）"

    return (
        f"{start:%H:%M}-{end:%H:%M}  "
        f"{item['title']}  @{location}"
    )


    if location:
        result += f"  @{location}"

    return result


# メイン処理
def main():
    if len(sys.argv) >= 2:
        target_date = sys.argv[1]

        try:
            date.fromisoformat(target_date)
        except ValueError:
            print("エラー：日付は YYYY-MM-DD 形式で指定してください。")
            return
    else:
        target_date = datetime.now(
            ZoneInfo("Asia/Tokyo")
        ).date().isoformat()

    schedule = load_schedule()

    daily_schedule = filter_schedule(schedule, target_date)

    # 開始時刻順に並べ替える
    daily_schedule.sort(key=lambda item: item["start"])

    print(f"{target_date} の予定 {len(daily_schedule)} 件")

    for item in daily_schedule:
        print(format_schedule(item))


if __name__ == "__main__":
    main()
