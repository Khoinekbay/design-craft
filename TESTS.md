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

## Ca đối chứng nguồn cho lượt cập nhật bản nháp 2.6

Ba đề để chạy agent sau; tiêu chí kiểm kết quả, không phải kết quả chạy.

| Đề | Kết quả kiểm được |
| --- | --- |
| Có ba đoạn quay cùng ly, tiêu đề và dải màu; một đoạn hiện khổ hẹp. Tuyển ví dụ phối màu. | Ba URL/mốc, một họ cho hero; mốc khổ hẹp có thể giữ lại nhưng không nói đã kiểm responsive. |
| Hai hero cùng tông xanh, một bên ảnh nhà, một bên bao bì; khác brief và thứ tự khối. | Không gộp chỉ vì màu giống, cũng không đem hai site so như A/B màu. |
| Khung dọc và ngang dùng cùng ảnh nhẫn; lời giới thiệu đặt khác vị trí, không thấy URL site. | Không khẳng định hai website độc lập hay đã xác nhận một triển khai. Ghi chung asset và giữ khác biệt bố cục nhìn được. |

## Kết quả kiểm bản 2.6

Bốn lượt Codex trên Windows, dữ liệu giả lập, chỉ đọc, không gửi tệp đi. Chấm theo đầu ra và vết đọc. Đây không phải kiểm thiết kế thực tế hoặc đối chứng độc lập trên mọi host.

| Ca | Kết quả quan sát |
| --- | --- |
| C02: ba đầu ra | Giữ đúng poster, caption và PDF; giữ mốc 08:30/10:00; phát hiện PDF khổ A4 dù nhãn nói A1, không báo đã in. |
| C04: caption ngang/dọc | Bắt lỗi tách số và đơn vị ở 16:9, vùng giao diện 9:16; đưa pixel riêng cho hai khung, không nhận đã nhìn render. |
| C08: thiếu MAP thật | Mở đúng path, ghi MAP thiếu; giữ 11/4 đăng ký, 19/4 nộp, đặt điều kiện 2–4 người cạnh hạn nộp. Không quét cả workspace. |
| C09: màu nhấn và mẫu lặp | Đọc đúng hai thẻ theo MAP; không ép màu thứ ba; đề xuất phép thử chỉ đổi màu nút và giữ ảnh là điểm dẫn. Hai clip chung hero tính một mẫu, site giày là mẫu khác, crop điện thoại không chứng minh responsive. |

14 bài kiểm hồ sơ đạt. Kiểm dựng gói cho Codex, Claude, Gemini, Antigravity; chỉ Codex đã chạy bốn ca hành vi trên. Một số lệnh đọc lặp lại khi môi trường hiển thị tiếng Việt sai mã; đây là hạn chế về hiệu suất, không tính là kiểm đạt thêm.
