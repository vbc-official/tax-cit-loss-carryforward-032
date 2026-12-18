# Kết chuyển lỗ 5 năm liên tục và lập Phụ lục 03-2/TNDN

> **Nhóm chuyên môn:** Thuế & Kế toán Doanh nghiệp 2026 | **Kho độc lập:** `vbc-official/tax-cit-loss-carryforward-032` | **Giấy phép:** MIT

Theo dõi chính xác số lỗ tính thuế phát sinh qua các năm, kiểm soát thời hiệu kết chuyển lỗ tối đa 5 năm liên tục và lập Phụ lục 03-2/TNDN đúng nguyên tắc FIFO trên Tờ khai quyết toán 03/TNDN.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Kết chuyển lỗ 5 năm liên tục và lập Phụ lục 03-2/TNDN** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp có lãi trong năm hiện tại và muốn chuyển số lỗ tính thuế từ các năm trước sang bù trừ.
- Cần rà soát số lỗ đã được thanh tra/kiểm tra thuế điều chỉnh so với số lỗ tự kê khai trên 03/TNDN các năm trước.
- Doanh nghiệp có đồng thời lỗ từ hoạt động SXKD thông thường và lãi/lỗ từ hoạt động chuyển nhượng bất động sản.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `tax-cit-loss-carryforward-032` để thực hiện: Kết chuyển lỗ 5 năm liên tục và lập Phụ lục 03-2/TNDN."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Kết chuyển lỗ 5 năm liên tục và lập Phụ lục 03-2/TNDN."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Kết chuyển lỗ 5 năm liên tục và lập Phụ lục 03-2/TNDN."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Thuế TNDN 67/2025/QH15 và Nghị định 320/2025/NĐ-CP quy định về xác định lỗ và nguyên tắc chuyển lỗ liên tục không quá 5 năm.
- Thông tư hướng dẫn lập Phụ lục 03-2/TNDN (Chuyển lỗ từ hoạt động sản xuất kinh doanh).
- Nguyên tắc bù trừ lãi/lỗ giữa hoạt động chuyển nhượng bất động sản và hoạt động sản xuất kinh doanh chính.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Tờ khai 03/TNDN 5 năm gần nhất** | Số lỗ phát sinh tại chỉ tiêu C1/B12 của các năm T-5, T-4, T-3, T-2, T-1. |
| **Biên bản thanh tra/kiểm tra thuế** | Số lỗ được cơ quan thuế chấp nhận điều chỉnh (nếu năm trước đã có quyết định xử lý). |
| **Thu nhập chịu thuế năm nay** | Chỉ tiêu C1 dương của hoạt động SXKD và hoạt động chuyển nhượng BĐS (nếu có). |
| **Phụ lục 03-2/TNDN năm trước** | Số lỗ đã chuyển trong các năm trước để tính ra số lỗ còn lại được chuyển tiếp. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Tờ khai 03/TNDN 5 năm gần nhất": "<Số lỗ phát sinh tại chỉ tiêu C1/B12 của các năm >",
  "Biên bản thanh tra/kiểm tra thuế": "<Số lỗ được cơ quan thuế chấp nhận điều chỉnh (nế>",
  "Thu nhập chịu thuế năm nay": "<Chỉ tiêu C1 dương của hoạt động SXKD và hoạt độn>",
  "Phụ lục 03-2/TNDN năm trước": "<Số lỗ đã chuyển trong các năm trước để tính ra s>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Tổng hợp số lỗ gốc và số lỗ sau thanh tra (nếu có)
  - Lấy số lỗ tính thuế (không lấy lỗ kế toán trên BCTC) từ các tờ khai 03/TNDN trong vòng 5 năm liền kề trước năm quyết toán.
  - Nếu có Quyết định xử lý sau thanh tra/kiểm tra làm giảm lỗ hoặc tăng thu nhập, cập nhật ngay số lỗ thực tế còn lại theo Biên bản thanh tra.

### Bước 2: Loại bỏ số lỗ đã quá thời hiệu 5 năm
  - Kiểm tra năm phát sinh lỗ: ví dụ quyết toán năm 2026 chỉ được chuyển lỗ tối đa từ năm 2021 trở lại đây; số lỗ năm 2020 còn dư sẽ hết hiệu lực.
  - Đảm bảo nguyên tắc chuyển toàn bộ và liên tục số lỗ vào thu nhập chịu thuế của các năm có lãi tiếp theo.

### Bước 3: Áp dụng nguyên tắc FIFO (nhập trước xuất trước) trên Phụ lục 03-2/TNDN
  - Ưu tiên chuyển hết số lỗ của năm cũ nhất (ví dụ 2021) trước khi chuyển tiếp lỗ của năm 2022, 2023...
  - Tổng số lỗ chuyển vào năm nay không được vượt quá Thu nhập chịu thuế sau khi trừ thu nhập miễn thuế (Chỉ tiêu C1 - C2).

### Bước 4: Xử lý bù trừ lỗ giữa hoạt động BĐS và SXKD thông thường
  - Thực hiện bù trừ lỗ của hoạt động chuyển nhượng BĐS vào lãi của hoạt động SXKD theo quy định của Luật 67/2025 (kiểm tra điều kiện bù trừ một chiều/hai chiều hiện hành).
  - Không gộp chung lỗ hoạt động được ưu đãi và không được ưu đãi sai nguyên tắc.

### Bước 5: Đối chiếu khớp Phụ lục 03-2/TNDN với Chỉ tiêu C3a trên 03/TNDN
  - Kiểm tra cột 'Số lỗ còn được chuyển sang các kỳ tính thuế sau' để theo dõi cho năm 2027.
  - Lưu bảng theo dõi lỗ lũy kế nhiều năm vào hồ sơ quyết toán thuế.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Số lỗ được chuyển tối đa trong năm = Thu nhập chịu thuế (C1) - Thu nhập miễn thuế (C2) (nếu dương).
- Thời hiệu chuyển lỗ: Tối đa 05 năm liên tục kể từ năm tiếp sau năm phát sinh lỗ.
- Số lỗ còn lại cuối kỳ = Số lỗ phát sinh ban đầu (hoặc sau thanh tra) - Lũy kế số lỗ đã chuyển các năm trước - Số lỗ chuyển kỳ này.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Lấy nhầm 'Lỗ kế toán sau thuế' trên Báo cáo KQKD (TK 421) để chuyển lỗ thay vì 'Lỗ tính thuế' trên tờ khai 03/TNDN (đã loại chi phí B4).
- [!] Quên cập nhật số lỗ bị giảm trừ sau khi có Biên bản thanh tra thuế, dẫn đến chuyển lỗ quá số thực tế còn lại.
- [!] Giữ lại lỗ của năm cũ để 'để dành' sang năm sau khi năm nay đã có lãi (vi phạm nguyên tắc chuyển toàn bộ và liên tục).

### Checklist đầu ra bắt buộc
- [ ] Phụ lục 03-2/TNDN hoàn chỉnh khớp với Chỉ tiêu C3a trên Tờ khai 03/TNDN.
- [ ] Bảng theo dõi lịch sử phát sinh và sử dụng lỗ 5 năm (có cột điều chỉnh theo Biên bản thanh tra).
- [ ] Bút toán kiểm tra đối chiếu giữa Lỗ kế toán và Lỗ tính thuế từng năm.
- [ ] Xác nhận số lỗ hết hạn 5 năm không còn giá trị chuyển tiếp.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/tax-cit-loss-carryforward-032.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\tax-cit-loss-carryforward-032` (Windows) hoặc `~/.gemini/config/plugins/tax-cit-loss-carryforward-032` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/tax-cit-loss-carryforward-032/` vào `.agents/skills/tax-cit-loss-carryforward-032` hoặc `.claude/skills/tax-cit-loss-carryforward-032`.

### Cấu trúc tệp trong Repository
```text
tax-cit-loss-carryforward-032/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/tax-cit-loss-carryforward-032/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
