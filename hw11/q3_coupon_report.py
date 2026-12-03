# -*- coding: utf-8 -*-
# 作業編號：HW11
# 姓名：蘇芳可
# 學號：D1475582

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

records = [
    {"id": f"{student_id}-R1", "visits": 40+S, "raw_orders": str(4+S%3)},
    {"id": f"{student_id}-R2", "visits": 20+S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30+S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10+S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10+S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,    "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,    "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10+S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10+S, "raw_orders": str(2+S%2)},
]
for record in records:
    print(record)

print("-" * 50)
print("學號", student_id, "測試一", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for rec in records:
    raw = rec["raw_orders"]
    v = rec["visits"]
    if raw is None:
        status = "缺漏"
        counts[status] += 1
        print(rec["id"], status)
    else:
        try:
            orders = int(raw)
        except ValueError:
            status = "格式錯誤"
            counts[status] += 1
            print(rec["id"], status)
        else:
            if not (0 <= orders <= v):
                status = "範圍錯誤"
                counts[status] += 1
                print(rec["id"], status)
            else:
                status = "有效"
                counts[status] += 1
                total_visits += v
                total_orders += orders
                rate = None if v == 0 else orders / v
                print(rec["id"], status, "兌換次數:", orders, "單筆轉換率:", rate)

overall_rate = None if total_visits == 0 else total_orders / total_visits
print("四類筆數:", counts)
print("有效總到站人次:", total_visits, "有效總兌換次數:", total_orders, "加總轉換率:", overall_rate)

print("-" * 50)
records[5]["visits"] = 3
print("學號", student_id, "測試二", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for rec in records:
    raw = rec["raw_orders"]
    v = rec["visits"]
    if raw is None:
        status = "缺漏"
        counts[status] += 1
        print(rec["id"], status)
    else:
        try:
            orders = int(raw)
        except ValueError:
            status = "格式錯誤"
            counts[status] += 1
            print(rec["id"], status)
        else:
            if not (0 <= orders <= v):
                status = "範圍錯誤"
                counts[status] += 1
                print(rec["id"], status)
            else:
                status = "有效"
                counts[status] += 1
                total_visits += v
                total_orders += orders
                rate = None if v == 0 else orders / v
                print(rec["id"], status, "兌換次數:", orders, "單筆轉換率:", rate)

overall_rate = None if total_visits == 0 else total_orders / total_visits
print("四類筆數:", counts)
print("有效總到站人次:", total_visits, "有效總兌換次數:", total_orders, "加總轉換率:", overall_rate)
