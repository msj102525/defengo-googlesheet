from datetime import datetime
import gspread

from db import open_ssh_tunnel, get_db_conn, get_sheet, daterange
from query import TOP5_SQL

START_DATE = datetime(2025, 12, 15)
END_DATE = datetime(2025, 12, 17)


def run():
    sheet = get_sheet()

    updates = []  # 🔥 batch update용

    with open_ssh_tunnel() as tunnel:
        tunnel.start()
        conn = get_db_conn(tunnel)

        try:
            with conn.cursor() as cursor:
                rows = sheet.get_all_values()

                for idx, row in enumerate(rows[2:], start=3):
                    user_id = row[1].strip() if len(row) > 1 else ""

                    if user_id.lower() == "stop":
                        print("STOP 발견 → 종료")
                        break

                    if not user_id or not user_id.isdigit():
                        print(f"[SKIP] invalid user_id: {user_id}")
                        continue

                    print(f"[RUN] user_id={user_id}")

                    cursor.execute(
                        TOP5_SQL, (int(user_id), START_DATE.date(), END_DATE.date())
                    )
                    result = cursor.fetchall()

                    data = {}
                    for r in result:
                        data.setdefault(str(r["play_date"]), []).append(r["max_wave"])

                    values = []
                    for d in daterange(START_DATE, END_DATE):
                        day = d.strftime("%Y-%m-%d")
                        waves = data.get(day, [])[:5]
                        values.extend(waves)
                        values.extend([""] * (5 - len(waves)))

                    start_col = 3
                    end_col = start_col + len(values) - 1
                    cell_range = (
                        f"{gspread.utils.rowcol_to_a1(idx, start_col)}:"
                        f"{gspread.utils.rowcol_to_a1(idx, end_col)}"
                    )

                    # 🔥 바로 쓰지 않고 모아둔다
                    updates.append({"range": cell_range, "values": [values]})

        finally:
            conn.close()

    # 🔥 여기서 한 번만 write
    if updates:
        print(f"[BATCH UPDATE] {len(updates)} rows")
        sheet.batch_update(updates)


if __name__ == "__main__":
    run()
