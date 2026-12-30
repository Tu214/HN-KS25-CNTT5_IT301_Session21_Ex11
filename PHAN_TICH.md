# Phân tích và thiết kế: kỳ nghỉ k đêm rẻ nhất

## 1. Input / Output

| Hàm | Đầu vào | Trả về thường | Trường hợp biên / bẫy |
|---|---|---|---|
| window_totals(nightly, k) | nightly: list số; k: int | List tổng của mọi cửa sổ k đêm | k>n hoặc bảng rỗng: []; k<=0: ValueError đúng thông báo; k=1: các giá trị từng đêm; k=n: một tổng |
| cheapest_stay(nightly, k) | nightly: list số; k: int | (ngày nhận phòng, tổng giá) | Không đủ k đêm: None; k<=0: ValueError; bằng giá chọn ngày sớm nhất |
| stays_within(nightly, k, budget) | nightly: list số; k: int; budget: số | List ngày có tổng <= budget, tăng dần | Không đủ k đêm: []; k<=0: ValueError; bằng ngân sách vẫn tính |
| stay_report(nightly, k, budget) | nightly: list số; k: int; budget: số | List hai dòng báo cáo | k>n: một dòng "{k} đêm: bảng giá chỉ có {n} đêm"; k<=0: ValueError |

## 2. Quy trình bốn bước

1. Tính lại: với mỗi ngày d, cộng nightly[d:d+k].
2. Phần lặp: hai cửa sổ liên tiếp có chung k-1 đêm.
3. Bỏ lặp: tổng mới = tổng cũ + đêm mới - đêm cũ; chỉ tính tổng đầu tiên từ đầu.
4. Đối chiếu: so sánh kết quả với sum(nightly[d:d+k]) trên dữ liệu nhỏ và kiểm tra biên.

## 3. Giải thuật window_totals và lưu đồ

- B1: Nếu k<=0, raise ValueError("số đêm phải lớn hơn 0").
- B2: Nếu k>n, trả [].
- B3: Tính tổng k đêm đầu, đưa vào kết quả.
- B4: Duyệt i từ k đến n-1.
- B5: Cập nhật tổng bằng cách cộng nightly[i], trừ nightly[i-k], rồi lưu tổng.
- B6: Trả danh sách tổng.

```mermaid
flowchart TD
 A([Bắt đầu]) --> B{k <= 0?}
 B -- Có --> C[ValueError]
 B -- Không --> D{ k > n?}
 D -- Có --> E[Trả []]
 D -- Không --> F[Tính tổng k đêm đầu]
 F --> G[Duyệt i từ k đến n-1]
 G --> H[Cộng đêm mới, trừ đêm cũ]
 H --> I[Lưu tổng mới]
 I --> G
 G --> J[Trả danh sách]
```

## 4. Chạy tay k=3

Tổng cửa sổ đầu ngày 0..2 = 2550.

| i | Đêm thêm | Đêm bớt | Tổng mới | Ngày nhận |
|---:|---:|---:|---:|---:|
| 3 | 1200 | 800 | 2950 | 1 |
| 4 | 1200 | 800 | 3350 | 2 |
| 5 | 800 | 950 | 3200 | 3 |
| 6 | 750 | 1200 | 2750 | 4 |
| 7 | 750 | 1200 | 2300 | 5 |
| 8 | 800 | 800 | 2300 | 6 |
| 9 | 950 | 750 | 2500 | 7 |

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi (tính tay) | Kết quả chạy thật |
|---|---|---|
| NIGHTLY, k=3, budget=2500 | totals=[2550,2950,3350,3200,2750,2300,2300,2500,3050,3550,3450,2850]; best=(5,2300); days=[5,6,7] | Trùng khớp |
| [500,300,300,500,300,300], k=2 | totals=[800,600,800,800,600]; best=(1,600), days=[1,4] với budget=600 | Trùng khớp |
| NIGHTLY, k=1 | totals=NIGHTLY; best=(6,750) | Trùng khớp |
| NIGHTLY, k=14 | totals=[13150]; best=(0,13150); budget 14000 -> [0] | Trùng khớp |
| NIGHTLY, k=15 | totals=[]; best=None; days=[]; báo cáo một dòng nêu bảng có 14 đêm | Trùng khớp |
| [], k=1 và k=0 | k=1: []; k=0: ValueError đúng thông báo | Trùng khớp |

## 6. Độ phức tạp, số phép cộng

Tính lại từng cửa sổ cần (n-k+1)(k-1) phép cộng, O(nk). Cửa sổ trượt cần k-1 phép cộng khởi tạo và n-k phép cộng khi trượt, tổng n-1 phép cộng, cùng n-k phép trừ; thời gian O(n). cheapest_stay và stays_within tái sử dụng window_totals rồi duyệt totals, O(n).

Với n=365.000, k=90.000: có 275.001 cửa sổ. Tính lại cần 275.001*89.999 = 24.749.814.999 phép cộng. Cửa sổ trượt cần 89.999+275.000 = 364.999 phép cộng và 275.000 phép trừ.
