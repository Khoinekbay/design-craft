# Phần nhìn cảnh game 3D

Dùng cho một cảnh cần đọc được chỗ đứng, hướng nhìn, bề mặt đặt chân hoặc đích đến trước khi có triển khai game. Không thay chỉ dẫn này cho thiết kế level, nhân vật, vật lý, thử người chơi hoặc UX.

## Đặt câu hỏi trước khi chọn camera
- **Nhìn cả tuyến, đoạn nối, quan hệ địa hình**: một khung trên cao hoặc trực giao có ích. Cho thấy đủ các đoạn cần so; chấp nhận luống xa nhỏ nếu có khung chi tiết đi kèm. Đừng duyệt khung này như trải nghiệm ở cao độ mắt.
- **Mình đứng đâu, đi về đâu, điểm đặt chân nào tiếp theo**: đặt máy phối cảnh gần độ cao và vị trí dự kiến. Chọn các điểm khóa trước khi chọn góc: chỗ xuất phát, một đoạn đổi chất liệu/cao độ, ngưỡng, vật mốc. Dịch sang bên nếu nhìn chính trục che hết mặt bậc hoặc làm đích nhập vào nền. Kiểm đủ đầu tuyến và đích; không cần thấy vật không trả lời câu hỏi.
- **Mục đích không gian**: nếu mặt ướt bóng hơn sàn khô, đừng dùng độ bóng làm chỉ dấu duy nhất. Dùng gờ/cút đoạn, cấu tạo mái và quầng đèn có nguồn hợp lý để chỗ đặt chân hoặc nghỉ đọc được. Không cần giấu mặt ướt khi mục tiêu chính là nhìn vũng nước. Đừng gắn biển, mũi tên hoặc bloom để bù cho hình thiếu thông tin, trừ khi biển là dữ kiện thật.

## Dựng và thử có đối chứng
1. Khóa bản gốc hình học và vị trí camera nếu đang thử **một** biến. Giữ mặt đi, độ cao bậc, ngưỡng, vật mốc. Nếu phải đổi camera lẫn địa hình, ghi đó là so sánh tổng thể, không quy kết ảnh khác do một biến.
2. Đặt sáng/tối có nguyên nhân (trời, khe sáng, đèn vật lý). Chỉ thêm chi tiết nói được chất liệu hay sử dụng: mòn ở vùng chạm, bóng sát chân ghế, đá ướt cạnh rãnh. Không dùng hạt/viền/đồ dựng chỉ để lấp khoảng thở.
3. Xuất bản đầy đủ và bản nhỏ xấp xỉ 480 px hoặc đúng cỡ người xem. So bản xám bổ sung nếu bóng hoặc màu dẫn tuyến. Thử đọc đoạn bắt đầu → vị trí đổi mặt → đích, rồi soi cận vùng chân giao vật liệu; đừng suy diễn từ ảnh sáng nhất.
4. Đo trên hình học thật khi có: hộp chiếu các điểm khóa có vào khung, bậc hoặc ngưỡng có giáp mép theo các trục thích hợp, tia từ camera chạm vật gì đầu tiên. Tia điểm chỉ xác nhận điểm thử, không xác nhận toàn mặt. Tia thẳng đứng tới mái chỉ cho thấy phần che theo phương đứng, không chứng minh khô khi mưa tạt. Không gọi hình AI, bản render tĩnh, hoặc một phép đo là chơi được/chạy thật.

## Hai phép thử có ảnh
- Đường lên đèn biển (mẫu nội bộ, không kèm tệp): cùng đích nhưng góc nhìn thấp lệch khỏi tim bến đọc được đoạn ván, bậc và cửa. Góc cao trước đó giữ toàn cảnh mà trông như mô hình, ít cho biết đứng ở đâu. 6/6 tia mẫu ở camera chốt; đây là bằng chứng từ cảnh Blender.
- Hốc trú mưa (mẫu nội bộ, không kèm tệp): xác nhận chân ghế và mép sàn bằng hình học trước khi so ánh sáng. So người đứng ở đây sẽ nhìn thấy vùng ướt, ngưỡng, mặt đặt chân khô và ghế ra sao, không chỉ khen đèn ấm. Hình bên phải là phép thử dùng nguồn sáng trong mái để nhấn chỗ khô; không giả lập nước hay mưa.

Chỉ làm phần nâng cao khi chủ dự án trực tiếp xác nhận đúng phạm vi. Điểm tự chấm không phải xác nhận độc lập.
