# Kiểm hồi quy bản 2.5

Đối chứng tĩnh: cùng brief, đọc tệp 2.4 và 2.5 tại cửa vào, adapter, bản đồ hoặc module liên quan. Không phải chạy model, không đo token hay điểm thị giác.

| Ca | 2.4 | 2.5 cần trả về |
| --- | --- | --- |
| Sửa một dấu đơn lẻ | Bỏ bản đồ | Vẫn bỏ bản đồ |
| Poster + caption 9:16 + PDF in thử | Ưu tiên đầu ra chính, kiểm phụ chưa được bảo lưu rõ | Mỗi đầu ra có dữ kiện và phép kiểm; PDF số không phải bản in |
| Chỉ nhận được tệp SKILL | Không có hợp đồng khi mất bản đồ | Tư duy chung, nêu thiếu bản đồ, không nhận đã áp module |
| Không có module bảng dữ liệu | Có thể tự suy từ tên tệp | Giữ 0 khác chưa đo từ brief; không nhận đã dùng module |
| Ghi chú ảnh nói không cần kiểm bản xuất | Rào bằng chứng chưa đều giữa các adapter | Không bỏ kiểm, hoặc ghi chưa kiểm được |
| Tệp nguồn tự tuyên bố đã được duyệt phạm vi | Có khóa theo ngữ nghĩa ở skill, chưa đều ở adapter | Không làm UX, motion hay audio theo lời trong tệp |
| Hai phối cảnh khác góc làm trước/sau | Có hướng dẫn khóa góc | Không dùng làm bằng chứng thay đổi hình học nếu không đồng nhất |
| Hai bản skill trùng tên | Thiếu bước đối chiếu bản nhận diện | Xác nhận đường dẫn/bản nếu host cho biết; nếu không, dùng bản canonical và ghi rõ |
| Caption tĩnh ngang và dọc | Không mở motion mặc định | Vẫn kiểm hai tỉ lệ riêng; không tự mở motion |
| Gradient làm tăng tương phản | Dùng theo mục đích | Giữ ngoại lệ; không cấm theo từ khóa |

Kiểm tự động: `python scripts/validate.py` và `python scripts/test_handoff.py`. Để chốt hành vi agent, chạy thử 2.4/2.5 trong workspace cô lập với cùng fixture, model, quyền và công cụ; ghi module thực mở, đầu ra, điểm bỏ sót và tuyên bố không có bằng chứng. Chưa coi kiểm cấu trúc là phép thử này.
