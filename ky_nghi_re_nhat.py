""""Tim ky nghi k dem lien tiep re nhat bang cua so truot."""

def window_totals(nightly, k):
    if k <= 0:
        raise ValueError("số đêm phải lớn hơn 0")
    n = len(nightly)
    if k > n:
        return []
    total = sum(nightly[:k])
    totals = [total]
    for i in range(k, n):
        # Them dem moi va bo dem dau cua cua so cu.
        total = total + nightly[i] - nightly[i - k]
        totals.append(total)
    return totals

def cheapest_stay(nightly, k):
    totals = window_totals(nightly, k)
    if not totals:
        return None
    cheapest_day = 0
    cheapest_total = totals[0]
    for day in range(1, len(totals)):
        # Chi cap nhat khi nho hon; bang gia thi giu ngay nhan phong som hon.
        if totals[day] < cheapest_total:
            cheapest_day, cheapest_total = day, totals[day]
    return cheapest_day, cheapest_total

def stays_within(nightly, k, budget):
    totals = window_totals(nightly, k)
    return [day for day, total in enumerate(totals) if total <= budget]

def stay_report(nightly, k, budget):
    totals = window_totals(nightly, k)
    if not totals:
        return [f"{k} đêm: bảng giá chỉ có {len(nightly)} đêm"]
    best_day, best_total = cheapest_stay(nightly, k)
    days = stays_within(nightly, k, budget)
    days_text = ", ".join(str(day) for day in days) if days else "không có ngày nào"
    return [f"{k} đêm rẻ nhất: nhận ngày {best_day}, tổng {best_total}", f"Vừa ngân sách {budget}: nhận ngày {days_text}"]

if __name__ == "__main__":
    nightly = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]
    for k, budget in [(3, 2500), (3, 2000), (14, 14000), (15, 9999)]:
        for line in stay_report(nightly, k, budget):
            print(line)
    try:
        stay_report(nightly, 0, 1000)
    except ValueError as error:
        print("Lỗi:", error)
