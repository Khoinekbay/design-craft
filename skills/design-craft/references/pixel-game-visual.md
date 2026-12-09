# Phần nhìn game pixel

Dùng khi cần mockup pixel-art của màn chơi hoặc cảnh, không phải sảnh chọn trò, bộ luật, va chạm hay hoạt ảnh.

## Sprite và trạng thái

- Khóa lưới, thứ tự ô và trạng thái đối chứng trước khi vẽ. Thử hình dáng trước màu: tai, mỏ, vị trí mắt cao hay râu cho bốn đường viền khác nhau. Nếu cần nhiều icon hơn kích thước cho phép, thử lưới gốc lớn hơn thay vì nhồi nét.
- Vẽ trên lưới nguyên, phóng bằng nearest hệ số nguyên khi có thể. So PNG cuối để bắt mờ do resize/render; chữ Việt không cần giả font pixel nếu dấu khó đọc. Giữ hiệu ứng nền ngoài ô nếu hoa văn làm mất silhouette. Ví dụ bảng pixel 320 xám (mẫu nội bộ, không kèm tệp).
- Dấu góc/hình nhỏ giúp nhận ra ô chọn màu nào cũng được. Không dùng dấu hoàn thành nếu chỉ đang chọn; không đánh giá luật ghép từ một ảnh. Nếu cảnh đã dày, giảm quầng/viền trước khi giảm độ nổi của icon.

## Cảnh có đường đọc

- Xác định điểm đầu, đích và chỗ chuyển mặt đất trước khi rải cây/prop. Mép cầu, chân bậc và cửa phải cùng đọc là một tuyến; bóng có chân, không cắt ngang chỗ nối quan trọng. Thử đưa tán/mái ra mép thay vì vẽ thêm mũi tên. Ví dụ làng 320 xám (mẫu nội bộ, không kèm tệp).
- Gắn nhãn cạnh vật hoặc một cạnh/chân vật, không đè lên ngưỡng nơi hướng đi cần rõ. Đường cần đọc ngay cả khi sắc nước/đất tương tự. Khi nhiệm vụ cần nhiều ngả hợp lệ, phân biệt chúng bằng hình và cấu trúc thay vì áp quy tắc một đường của ví dụ.
- Giữ dữ liệu và bố trí mục tiêu giữa A/B, ghi rõ thứ đã dời. Xuất khung thật và xám, so góc bị cắt, tiếp xúc nhìn thấy và tỷ lệ sprite. Có thể kiểm raster liên kết màu đường để bắt khe, nhưng không coi đó là pathfinding, collision hay thử nghiệm di chuyển.
