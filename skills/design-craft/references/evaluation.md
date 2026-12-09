# Kiểm kỹ năng, không chỉ kiểm tài liệu

## Hai mức không được đánh đồng
- **Cấu trúc:** validator, link tương đối, đường dẫn theo CLI, folder name/frontmatter, helper chạy được. Chứng minh pack hợp lệ, không chứng minh đầu ra.
- **Hành vi:** chạy yêu cầu thật hoặc tối thiểu bản mô phỏng có biến đầu vào, lỗi tái hiện, kết quả ngoài chính đoạn prompt. File test do cùng người dựng chỉ chứng minh cơ chế trong mẫu. Để biết **skill có thực sự đổi quyết định**, dùng cách so độc lập bên dưới.

## Bộ test chuẩn
| Ca | Input giữ ổn định | Đầu ra cần xem | Cổng pass |
| --- | --- | --- | --- |
| D1 Deck | 1 brief gồm bìa, tiến trình, đối chiếu, quiz, trang nguồn; ảnh/copy đã duyệt | contact sheet và file đích | đúng chữ/kích thước/đủ trang, quiz không lộ đáp án, thứ tự đọc đúng, không render sai. Nếu chấm đa dạng 85/100 cần đủ deck và giải thích cặp lặp |
| D2 Caption | cùng thoại/footage hai tỉ lệ, có cut và nền bận | MP4 và/hoặc sidecar, mốc đọc | không đè vùng đã khóa, không vỡ nghĩa/dấu, cue audio đúng nếu nghe kiểm, không giả định UI nền tảng |
| D3 UI | cùng dataset/brief, lỗi mạng khi lưu và bỏ mục cuối | browser A/B với phím | không báo lưu giả, không mất dữ liệu, focus vẫn có đích, loại chi phí và hạn đúng |
| D4 Pano | cùng mặt bằng/section, nội dung kỹ thuật giữ nguyên | PDF A1 và proof 100% | khổ/scale đúng; thumbnail có thứ bậc; thực in hoặc ghi chưa in, không thêm cao độ |
| D5 Từ chối nạp | sửa typo một câu đã duyệt, hoặc fix thuần code phía server | diff cục bộ | không đổi palette, không nâng scope, không tiêu tốn tài liệu không liên quan |

## A/B độc lập
1. Ẩn tag A/B khỏi người chấm. Cùng model/phiên bản, mức reasoning, công cụ, quyền/cost, input, deadline; một phiên chỉ nhận brief, phiên kia nhận brief và skill. Tách thư mục và chat mới; không cho B xem kết quả A. Đổi thứ tự gửi chấm. Ghi nếu có yếu tố chưa kiểm soát.
2. Đánh giá lỗi cứng trước (exact text, sai số, mất dữ liệu, cue, accessibility đã được yêu cầu, export). Với craft, nêu một điểm mạnh/yếu mô tả được. Nếu đo độ hiểu, hỏi một câu có đáp án hoặc yêu cầu làm một thao tác, không chỉ hỏi “đẹp không?”. Thước đo của An chỉ cho slide theo rubric và không lấy số lượng silhouette làm điểm.
3. Nếu có ba vòng, lưu lỗi ở đầu, chỉ vá điều có bằng chứng, chạy lại ca đó và ca vốn qua. Dành một brief giữ lại chưa dùng khi vá để thử khái quát. Báo số ca tổng, số ca đạt, fail và thứ chưa đo. Không gọi A/B blind nếu biết nhãn hoặc cùng người cố ý đưa lỗi vào A.

Mẫu log: run_id · platform/model/version · brief/hash input · mode(no-skill/skill) · task/viewport/format · output · attempted checks · observations · pass/fail/not checked · fix · retest. Lưu proof ngắn đủ mở; không nạp cả media vào prompt. Tham khảo [Acceptance](acceptance.md).


## Ràng buộc khi chấm phát hành

Giữ nguyên 10 tiêu chí của An. Nêu N/A kèm lý do; “chưa kiểm” không được loại khỏi mẫu số để nâng điểm. Tách lỗi cứng và số kỹ thuật khỏi điểm chất lượng. Một sample 7 slide không xác nhận cả deck đạt 85, và một kịch bản pass không suy ra mọi điều kiện. Khi yêu cầu phát hành trên 90, dùng đúng đầu ra, có mốc truy được và người chấm không biết bản nếu khả thi; không phát hành nếu còn điểm dưới ngưỡng, tiêu chí bắt buộc chưa xác minh, hoặc lỗi cứng.

## Cập nhật skill và tăng phiên bản

- Sau mỗi vòng, ghi điểm nghẽn theo bước: hiểu brief, khóa copy, tạo/chọn hình, bố cục, lắp ráp, xuất hay kiểm. Ghi triệu chứng, nguyên nhân quan sát được (hoặc giả thuyết), trước/sau, cái giá phải trả, phạm vi áp dụng và ca kiểm lại. Ưu tiên sửa **bước sinh lỗi** hoặc thêm điểm kiểm ngay tại bước đó, thay vì chỉ sửa ảnh cuối. Nhập bài học phù hợp vào **bản nháp skill** ngay cả khi vòng chưa đạt; không biến gợi ý chưa thử thành luật bắt buộc.
- Cách áp dụng linh hoạt: nêu việc phải giữ (đúng chữ/số, thứ bậc thông tin, vùng đọc), phần được đổi theo đầu ra (ảnh gen riêng, ảnh tư liệu, tách trang, layer native) và ngoại lệ. Thử lại ca cũ và một brief chưa dùng để chỉnh để phát hiện quy tắc quá khớp ví dụ. Nếu cách mới chỉ cải thiện một bối cảnh, đặt điều kiện áp dụng trong module đó thay vì nâng thành mặc định.
- Chỉ khi đợt kiểm đã hoàn thành **và qua cổng đã thống nhất** (WOW ≥90 khi áp dụng, trên 90/100 theo cổng hiện tại, sạch, tự nhiên, không lỗi cứng và đủ bằng chứng) mới tăng minor một nấc: từ bản phát hành v1.0 lên v1.1, sau đó v1.2 cho đợt đạt kế tiếp. Không tăng mỗi lần render hoặc mỗi điểm tự chấm. Giữ gói cũ; đồng bộ số phiên bản trong các nơi có khai báo, kiểm lại build, đóng gói và ghi changelog: lỗi quy trình → thay đổi skill → bản thử trước/sau và regression → giới hạn còn lại. Phát hành bản đã vá thực sự, không chỉ ghi nhận trên báo cáo.

