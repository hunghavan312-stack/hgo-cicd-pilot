# HGO.TOAN08.AUDIT.CH1_2 — Báo cáo kiểm lại Toán 8 Chương I–II + HK I

Ngày: 13/12/2026 · Chỉ đọc, không sửa tệp nào trên Drive · Hưng quyết định

## Phạm vi
02.PHIEU (cụm 01, 02) · 03.KEY (cụm 01, 02) · PILOT.CH1 v0.3 mục 3 · HK1.BU v0.1 (bài bù II–V, đề giữa kỳ, đề cuối kỳ).

## Kết quả
- 105 biên nhận khớp khi tính lại (sympy 1.14.0) + 1 phản ví dụ cố ý, thước bắt đúng.
- Phép tính trong kho: không thấy sai.

## Lỗi trong tài liệu kho
1. Đề cuối HK I, câu 4 dùng nguyên số liệu Phiếu 09 (AB 9, AC 12, BC 14, AD 3) → lộ đáp án. Đề xuất thay (CHƯA ghi Drive): AB 6, AC 9, BC 10; MN 5; AD 2 → AE 3; BI 4, IC 6. Điểm 0,75/0,75/1. Nhắc trong đáp án: BI/IC = AB/AC (dễ đảo).
2. Đề giữa HK I, câu 5: câu chấm 0,5 điểm viết mơ hồ, cần viết lại tiêu chí.

## Lỗi của người làm (tự bắt / bị bắt)
- Tự bắt: thước "phân tích triệt để" bản đầu sai; nhầm PTD.01 là "phân tích đa thức" (đúng: Phân thức đại số, HK II).
- Bị bắt: thiếu khoảng 12 biên nhận (đã bổ sung qua 2 vòng sửa).

## Chỉ số tự bắt (HGO.CRITICAL.THINKING.METRIC.01)
3/5 lỗi thật (vòng 1). Sổ: so_tu_bat.csv.

## Kiểm duyệt
Vòng 1: ĐẠT CÓ ĐIỀU KIỆN. Vòng 2: ĐẠT CÓ ĐIỀU KIỆN — hai điều kiện (dòng điểm GK-5, CK-2; báo cáo này) đã làm sau vòng 2, chưa có vòng 3 theo quy tắc tối đa 2 vòng.

## Chưa kiểm
Yêu cầu cần đạt chính thức · hình vẽ, bản in · câu định tính (III.2–4, V.1) · tài liệu khác trong kho.

## Cần Hưng quyết
1. Duyệt câu 4 thay thế để ghi vào HK1.BU (bản mới, không sửa bản cũ).
2. Viết lại tiêu chí câu 5 đề giữa kỳ.

## Bổ sung 13/12/2026 (sau khi Hưng xác nhận)
- HK1.BU v0.2 tạo trên Drive (bản mới, v0.1 giữ nguyên): https://docs.google.com/document/d/1qUa2ZdFVujDFljxyzHzkWz_w4HbpcMrvNXRkQIP1uzg/edit
- HGO.TOAN08.AUDIT.PTD: PTD.01 v0.2.1 + phiếu/đáp án 03 — bien_nhan_ptd.csv (27 khớp, 1 không kiểm được, 1 phản ví dụ miền xác định thước bắt được).

## Chạy lại
pip install sympy
python -I audit.py > bien_nhan.csv
python -I ptd_audit.py > bien_nhan_ptd.csv

Thư mục này là hồ sơ lưu vết C4 của HGO.B026.PIPE.01. Merge PR = Hưng duyệt khoá phiên bản; không sửa sau khi merge, chỉ thêm bản mới.

## Kiểm duyệt PTD (REVIEW.01, agent riêng): ĐẠT CÓ ĐIỀU KIỆN → vòng sửa 1 đã làm
- Thêm biên nhận điều kiện câu C; tách PTD-8 (phần đại số KHỚP / phần trang SGK KHÔNG KIỂM ĐƯỢC); thêm phản ví dụ "ghi thừa điều kiện"; bỏ PTD-7, hạ PTD-2 thành hình thức.
- Lỗi tài liệu: ngày hiệu chỉnh 02/11 ở đầu tệp lệch nhật ký v0.2.1 (09/11). Không có lỗi toán.
- Tự bắt PTD: 3/7. Vòng sửa 1 chưa qua kiểm lại.
