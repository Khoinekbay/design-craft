# Audit Design Craft 2.5

Bản 2.5 giữ một skill và bản đồ. Đường dẫn được kiểm bằng máy; quy tắc phạm vi không phải cơ chế khóa quyền đọc tệp. Xem [kiểm hồi quy](TESTS.md) cho giới hạn của đợt này.

## Bối cảnh audit bản 2.4

**Phán quyết:** Bản 2.3 dùng được và đã có module riêng, nhưng cách vào vẫn dài và dễ nạp dư. Bản 2.4 tổ chức cách tra gọn hơn; chưa có đối chứng hành vi agent để coi là bản thay thế đã được chứng minh. Đây là audit cấu trúc và đường dẫn, không phải thêm một đợt chấm thị giác hay chứng minh model dùng đúng module trong mọi lần chạy.

## Thay gì và vì sao

| Phát hiện ở 2.3 | Sửa ở 2.4 |
| --- | --- |
| Ba adapter đều bảo mở hợp đồng chung rồi skill, trùng với hướng dẫn trong skill. | Chọn bản native hoặc canonical; hợp đồng chung chỉ tra thêm. Tư duy chung (khóa brief, chọn đối chứng, giữ phiên bản gốc, kiểm file thật, giao bằng chứng và giới hạn) vẫn ở cửa vào; hợp đồng đầy đủ giữ nguyên. |
| Danh mục mọi việc nằm ngay trong tệp được nạp khi dùng skill. | [Bản đồ theo việc](skills/design-craft/MAP.md) tách riêng. Sửa nhỏ có thể không mở; việc chuyên biệt đi vào một module mặc định. Không thêm nhiều skill cạnh tranh cùng kích hoạt. |
| Chữ Việt/phụ đề và motion đứng chung tuyến, dễ hiểu là cứ làm video thì nạp motion. | Tách phụ đề tĩnh khỏi cổng nâng cao; không có đường Markdown từ nhánh phần nhìn sang nội dung UX/motion nếu không đi qua cổng. Tài liệu có sẵn không cấp quyền thực hiện. |
| README trộn phần bắt đầu với ghi chú qua nhiều bản. | Để README chỉ đường; [lịch sử](VERSIONS.md) giữ đủ kết quả và giới hạn của các bản đã công bố. |

Bản 2.4 nội bộ giữ nguyên 59 tệp tham chiếu và ảnh theo checksum. Bản công khai không phát hành ảnh nội bộ.

## Rà đường đi theo tình huống

| Tình huống | Vào đúng chỗ | Không mở mặc định |
| --- | --- | --- |
| Sửa một dấu tiếng Việt đã biết, không đổi bố cục | Tư duy chung ở cửa vào; chỉ tra Chữ Việt nếu chưa hiểu lỗi dấu | Kho nguồn, quy trình dựng cả deck |
| Deck ít chữ nhưng mất nhịp phát hiện → chứng cứ | Trình chiếu kể chuyện | Toàn bộ thư viện PowerPoint |
| Pano xem từ xa ổn nhưng không đọc mốc cao độ | Pano A1; chỉ bổ sung Editorial/In nếu phải làm tệp in | Portfolio, lịch sử dự án |
| Trang học cần sơ đồ đọc cùng lời giải | Web học tập | Luồng/behavior |
| Bộ lọc hay hạn nộp cuộc thi đang trình bày mơ hồ | ARCH OS nếu chỉ sửa phần nhìn | Runtime, nếu chưa được giao |
| Phân biệt số 0 với mốc chưa đo | Bảng dữ liệu | Bố cục landing page |
| Giữ chữ “1,5 cm” trên ảnh dọc 9:16 và ngang 16:9 | Phụ đề tĩnh | Motion, SFX, kho video |
| Đề lại một vị trí camera cho cảnh game | Game 3D | Navmesh, gameplay hay game pixel |
| Brief có chữ “UI” nhưng không yêu cầu đổi luồng | Module phần nhìn phù hợp | Cổng UX không vì thế tự mở |
| Nguồn không khớp nhau về cách đặt phụ đề | Module hiện tại; chỉ tra mốc và điều kiện cụ thể ở Sổ nguồn | Nạp cả danh mục |

Bảng trên là rà tài liệu theo tình huống, không phải kết quả chấm mù agent. Validator kiểm 12 lối trực tiếp, graph không lọt cổng nâng cao, không orphan module, link nội bộ và ba bản staging. Codex nhận diện bản native trong thư mục cô lập, không chạy model; chưa chạy native Claude/Gemini. Không tự mở lại lịch audit hoặc làm UX.
