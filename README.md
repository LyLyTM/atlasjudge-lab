# atlasjudge-lab

Kiểm chứng số học abstract **ATLAS** (arXiv:2612.47363, Desai & Sengamedu, nộp 29/12/2026) — hệ topic model tinh chỉnh bằng LLM rồi chưng cất thành classifier T5. Lab không chạy hệ gốc; chỉ phân tích các con số abstract tự in, bằng thư viện chuẩn Python thuần (`Fraction`), kèm 16 test.

*English summary: arithmetic audit of the ATLAS abstract — self-judged gain vs cross-family judges, conditional pooled gain, sign-test thresholds over 14 configurations, implied SE/SD behind p<0.001, cost-band width and projection extrapolation, baseline-dependence of a +17.7-point gain.*

## Số liệu gốc (abstract)

- LLM-judged label accuracy (agreement với chính labeling LLM Claude 3.7 Sonnet) tăng **+17,7 điểm** so baseline unsupervised (Mid-level resolution; 14 cấu hình, 3 dataset, 1K–100K document).
- Hai judge họ model khác chấm held-out document trước/sau refinement: pooled gain **khoảng 10 điểm** "where the loop ran, but not in every run".
- Inference rẻ hơn **71–213×** gán nhãn LLM từng document (số 5M document là projection); 500K document có cấu trúc tốt xử lý dưới 1 giờ.
- Độ phân giải mịn nhất: **77 topics** so 8 của TnT-LLM; Topic Actionability Score **6,17 vs 5,38 (p<0,001)**, abstract tự ghi chênh đến từ granularity.
- Abstract không in: baseline accuracy tuyệt đối, CI cho gain nào, số run loop chạy/dương, đơn vị chấm của p<0,001, thang TAS.

## Phát hiện

1. **43,5% headline là vòng tròn judge.** Tự chấm +17,7 co còn ~10 khi đổi họ judge: phồng 7,7 điểm, gấp 1,77×. Kể cả khi "about 10" chỉ là làm tròn tới nguyên ([9,5; 10,5]), phần phồng vẫn [7,2; 8,2] điểm, tỉ số [1,686; 1,863]. Hệ được tối ưu theo nhãn của một LLM rồi chấm bằng agreement với chính LLM đó — abstract tự cung cấp tương phản cho thấy gần nửa gain biến mất khi judge độc lập hơn.
2. **Pooled gain ~10 là gain có điều kiện.** "Where the loop ran" — nếu loop chỉ chạy ở tỉ lệ f của run, gain không điều kiện là 10f: f=1/2 cho 5,0 điểm, f=1/4 cho 2,5. Abstract không in f, cũng không in bao nhiêu run gain dương.
3. **"Not in every run" che cả hai phía ngưỡng ý nghĩa.** Với 14 cấu hình, sign test một phía cần ≥11/14 run dương mới p<0,05 (11/14: p=0,0287; 10/14: p=0,0898). Câu chữ tương thích cả 13/14 lẫn 8/14. Hơn nữa 14 cấu hình lồng trong 3 dataset: nếu đơn vị độc lập là dataset, SE rộng hơn 2,16× so tính theo cấu hình.
4. **p<0,001 cho TAS hàm ý độ chính xác abstract không chứng minh.** Chênh 0,79 điểm (+14,7% tương đối) với p<0,001 hai phía ép SE<0,240. Nếu đơn vị chấm là topic (77 vs 8), SD gộp phải <0,646 — rất chặt cho điểm actionability do người/LLM chấm; nếu đơn vị là document (1K–100K), p<0,001 gần như tự động và không nói gì về hiệu ứng theo topic. Abstract không nêu đơn vị, thang điểm, hay SD. So sánh lại không cùng độ phân giải: 77/8 = 9,625× topics, chính abstract ghi chênh TAS đến từ granularity.
5. **Dải chi phí rộng đúng 3,0× và dựa ngoại suy 50×.** 71–213× tương ứng tiết kiệm 98,59–99,53%; đầu nào áp cho trường hợp nào abstract không tách. Con số 5M document là projection từ dataset tối đa 100K (ngoại suy 50×), và ở tốc độ 500K/giờ thì 5M mất 10 giờ tuyến tính — "sub-linear scaling" không kèm số đo tại 5M.
6. **+17,7 điểm không baseline không đổi được sang cắt lỗi.** Baseline tối đa khả thi 82,3. Cùng +17,7 điểm là cắt 25,3% lỗi nếu baseline 30, 35,4% nếu 50, 59,0% nếu 70, 88,5% nếu 80. Abstract cũng chỉ nêu gain ở Mid-level resolution trong 14 cấu hình: chọn max trong 14 cấu hình nhiễu chuẩn hoá kỳ vọng phồng ~1,71σ, abstract không nói cấu hình/độ phân giải có tiền đăng ký hay chọn sau.

## Chạy

```bash
python3 -m unittest -q   # 16 test
python3 benchmark.py     # 6 bảng số
```

## Giới hạn

Chỉ audit abstract; toàn văn có thể chứa baseline, CI, số run và đơn vị chấm mà abstract bỏ qua. "About 10" được xử lý như làm tròn tới nguyên — nếu là xấp xỉ lỏng hơn, dải phồng rộng hơn. Sign test giả định 14 cấu hình là đơn vị run của câu "not in every run", abstract không khẳng định điều này.
