# Chọn công cụ dựa trên đầu ra

| Nhu cầu | Dùng sẵn trước | Probe không phá dữ liệu | Đừng làm |
|---|---|---|---|
| Ý tưởng/cấu trúc và QA | Markdown + refs + HTML phác | Mở 1 mẫu thật, so vai trò và nhãn nhỏ | Không cài extension chỉ để tạo checklist |
| Chữ có thể sửa hoặc cần in | Renderer native (ứng dụng slide/design hiện có; định dạng user yêu cầu) | Xuất 2 trang: trang dày + trang style; mở file, kiểm chữ selectable nếu yêu cầu | Không gọi ảnh mô phỏng là PPTX editable |
| Ảnh/gen bố cục | Công cụ ảnh có quyền dùng, dùng reference phù hợp | Chạy 1 mẫu kiểm chữ/crop; giữ phần đẹp và sửa fallback khi sai | Không auto mua credit, tự đưa ảnh riêng lên cloud hoặc lấy ảnh gốc làm tài sản publish |
| Dựng clip/motion | Timeline hiện có; FFmpeg để probe/cắt/encode khi phù hợp | Kiểm tỉ lệ, timebase, frame, audio track; xem shot stress tại cỡ đích | Không gọi shell với lệnh không hiểu từ repo; không ghi đè media gốc |
| UI/interaction | Stack hiện có; browser và test harness hiện tại | Một lát cắt có error/retry/empty, viewport rộng+hẹp, Enter/Tab và trạng thái lưu thực tế | Không kéo toàn bộ 21 repo, không suy Lighthouse tương đương usability |
| Nguồn/asset local quá lớn | File gốc trên máy được phép, chọn đúng đoạn | Kiểm tên byte/hash khi cần, đọc mốc có tác dụng, tham chiếu tập nhỏ | Không tải lại kho 2GB hoặc đồng bộ không được giao |

**Hồ sơ probe:** “câu hỏi → công cụ/phiên bản thực thấy → input thử → lệnh thao tác hoặc trang → artifact → kết quả và thứ chưa thử”. Nếu failure: tìm đường đủ chức năng một lần, ghi dữ liệu/hạn chế và đổi hướng; không tool-hop vô hạn. Khi chỉ nêu khả năng, nói rõ chưa chạy.

**Skill / scripts / MCP / plugin:** skill kể **cách quyết định**; script đọc file/rà link hoặc đo điều lặp lại tại chỗ; MCP chỉ đáng thêm khi cần thao tác có interface dùng lại trên dữ liệu/dịch vụ chưa truy cập được bằng khả năng hiện hữu; plugin là hình thức phát hành khi cần phân phối nhiều skill/MCP/tính năng. Không dùng manifest dây chuyền để gán quyền, khóa nền tảng hay khai “có tích hợp” khi chưa bật connector. Bản này chỉ có skill và script kiểm/đóng gói.

