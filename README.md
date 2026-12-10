# Design Craft 2.6

**Bắt đầu:** mở [SKILL.md](skills/design-craft/SKILL.md) để dùng tư duy chung. Chỉ tra [bản đồ theo việc](skills/design-craft/MAP.md) nếu cần chuyên môn sâu hơn. Không đọc hết 12 nhóm, không nạp kho nguồn làm mặc định.

- **Chat không có bộ nạp tệp:** gửi SKILL.md và đúng module cần dùng; dùng bản đồ để tìm module, không trông đợi chat tự đọc toàn ZIP.
- **CLI:** mở thư mục đã giải nén với adapter phù hợp, hoặc dựng bản riêng từ thư mục gốc bằng Python 3.10+:
  
  ~~~text
  python scripts/stage.py codex ../design-craft-codex
  python scripts/stage.py claude ../design-craft-claude
  python scripts/stage.py gemini ../design-craft-gemini
  ~~~

  Nếu có trùng tên `design-craft`, kiểm đường dẫn/bản đang được nhận diện bằng thông tin host cung cấp. Nếu không xác định được, mở tệp canonical và ghi như vậy; không tự xóa bản khác.

  Các lệnh này chỉ tạo thư mục mới, không cài toàn cục, không gọi mạng và không ghi đè. Khi ghép vào repo đang dùng, giữ chỉ dẫn cũ và ghép có kiểm.
- **Tra thêm:** [hợp đồng chung](handbook/CORE.md), [cách viết skill đa nền tảng](handbook/AUTHORING-NOTES.md), [lịch sử bản và kết quả tự chấm](VERSIONS.md).
- [Biên bản audit và 10 tình huống tra thử](AUDIT.md). **Kiểm cấu trúc:** `python scripts/validate.py`. Đây không phải đo chất lượng đầu ra của model.

Bản 2.5 sửa cách tra tài liệu, kiểm từng đầu ra, xử lý thiếu module và phân biệt bằng chứng với quyền. Xem [kiểm hồi quy](TESTS.md) và [kiểm hồ sơ bàn giao](HANDOFF.md).

**Bản công khai:** hướng dẫn và mã kiểm tra, không gồm video gốc, ảnh mẫu nội bộ, nhật ký dự án hay tài nguyên bên thứ ba để tải lại. Các liên kết nguồn là tài liệu tham khảo, không hàm ý quyền tái sử dụng.

## Bản 2.6

Bản 2.6 giữ nền nội dung công khai, bổ sung đường vào ngắn, kiểm đối chiếu nhiều đầu ra và thẻ màu nhấn/gom cụm/gộp mẫu trùng. Không gói media nội bộ. Đã kiểm bốn ca hành vi trên Codex Windows; các host khác đã kiểm dựng gói, chưa chạy đối chứng hành vi. Xem [kết quả kiểm](TESTS.md#kết-quả-kiểm-bản-26).
