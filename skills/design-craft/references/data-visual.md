# Phần nhìn bảng dữ liệu

Dùng khi người xem cần so sánh, đọc ngưỡng hoặc nhận ra điều chưa biết. Không biến mô hình ảnh thành dữ liệu sống hay thử nghiệm hành vi.

## So lượng, giữ đơn vị và mẫu số

- Khóa dữ kiện: mốc thời gian, đơn vị, mẫu số, cách hiểu ngưỡng (>, ≥, <), và nghĩa của giá trị thiếu. Nếu mẫu số khác nhau, chọn so số tuyệt đối hay tỷ lệ theo câu hỏi; khi dùng tỷ lệ vẫn hiển thị mẫu số. Không thêm xu hướng nếu chỉ biết một mốc.
- Dùng cùng thang và gốc phù hợp cho độ dài thanh cần so trực tiếp. Ghim ngưỡng ở tọa độ đúng; nếu 21/24 và ngưỡng là 20, chỉ một đơn vị vượt, tình trạng vẫn có thể “còn 3”. Dùng chữ sát giá trị đúng hàng, gạch/viền chỉ hỗ trợ. Nếu mỗi ô biểu thị số lượng, không gọi đó là sơ đồ vị trí.
- Không bắt mọi bảng thành biểu đồ. Bảng phù hợp để tra nhiều giá trị chính xác hoặc xử lý nhiều nhóm nhỏ; vạch trực tiếp hữu ích khi phải nhận ra chênh lệch tức thì. Ví dụ sức chứa 320 px, xám (mẫu nội bộ, không kèm tệp).

## Phân biệt 0 với không biết

- Hiện số 0 như một quan sát khi nguồn đã đo được 0; dùng nhãn “không có số đo” hoặc chính xác hơn nếu nguồn giải thích được. Không vẽ cột hay điểm 0 cho dữ liệu thiếu. Không tự dùng nét phẳng, suy ra nguyên nhân hoặc gợi thời điểm hồi phục.
- Với các mốc rời, dùng điểm tại mốc đo, đặt ký hiệu hoặc vùng đánh dấu thiếu cạnh đúng mốc; không nối đường qua khoảng mất nếu không có phương pháp nội suy được duyệt và mô tả rõ. Nếu mốc cách không đều, trục thời gian cũng phải giữ khoảng cách thật hoặc ghi rõ đây là các hạng mục rời. Ví dụ lưu lượng 320 px, xám (mẫu nội bộ, không kèm tệp).
- Dải tô ở ví dụ chỉ khoanh một mốc; nếu dải có thể bị hiểu là thời lượng, dùng dấu tại mốc hoặc ghi chính xác ý nghĩa. Đường lưới không được cắt nhãn hoặc giống số đo ở vùng rỗng.

## Kiểm bản xuất

So A/B cùng dữ liệu. Đối soát góc nghĩa trước (ngưỡng không đồng nghĩa công suất; số 0 không đồng nghĩa thiếu). Từ bố cục gốc kiểm trục, số lượng, vị trí điểm và mốc; từ PNG kiểm nhãn và đọc khi mất màu ở cỡ hẹp. Không dùng mockup để nhận đạt WCAG, trình đọc màn hình, trạng thái tải sống hoặc khả năng reflow của trình duyệt.
