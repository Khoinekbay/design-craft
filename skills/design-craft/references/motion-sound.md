# Motion, phụ đề và SFX

**Chọn đúng loại việc:** lớp chữ động có nền riêng khác phụ đề lời nói; chuyển động UI khác motion quảng cáo. Luôn để thông tin bắt buộc có ở trạng thái ổn định, không chỉ ở frame thoáng qua. Dùng chữ nghệ thuật/cú máy khi giải thích chuyển cảnh hoặc nhấn từ khóa, không bắt cả câu chạy. Trên UI, thao tác phải hoàn tất ngay cả khi motion giảm hoặc tắt; đừng dùng animation làm dấu hiệu độc nhất của lỗi/thành công.

### Lập cue
- Layer 1: nền/hình, vùng bảo vệ, động tác. Layer 2: toàn nghĩa lời. Layer 3: nhấn hoặc label. Nếu label còn tên cũ lúc cue nói tên mới, đổi mốc nhãn chứ không thêm tầng chữ. Dấu Việt ở vào/giữ/ra. Khi từ nhấn chạm dấu khác, nới hộp/crop hoặc đổi offset trước khi đổi font.
- Mark source in/out, cut, timebase xuất và lane cho từng tỉ lệ. Nếu cue đổi theo hình, nhìn frame cuối/cắt đầu; nếu lời bắc cầu qua cut thì đóng mở theo thoại, không áp ngưỡng A02 mù quáng. Chạy thử slow/normal và xem muted. Ảnh A02 từ bản encode (mẫu nội bộ, không kèm tệp).
- Không suy safe zone TikTok organic từ tài liệu quảng cáo: ghi phiên bản player/reel, overlay thật hay giả lập, các vùng chạm. 16:9 có thể tận dụng cạnh trống; 9:16 test vùng mặt/tay/sản phẩm và giao diện. Mặc định tránh chép lời đè lên chữ đốt sẵn nếu không có mục tiêu khác.

### Âm thanh
1. Xác định trước câu người nghe cần hiểu, nguồn VO/NAT, hiệu ứng cần giải thích hành động và giới hạn nội dung/asset. Nếu không có quyền hay tool nghe, giữ note “chưa kiểm thoại/SFX”; âm tổng hợp chỉ là giả định.
2. Tách VO, NAT/SFX và nhạc. Test riêng thoại, thoại + nền, mix đầy đủ; kiểm từ cuối câu, đoạn nền lên cao, chuyển góc và cú chuyển đột ngột. Thử loa điện thoại/mono nếu đó là nơi phát; đừng tuyên bố LUFS đạt khi chưa đo hoặc chưa có spec đích. Có thể dùng hiệu ứng nhẹ để nhấn thao tác nhưng nếu che phụ âm hoặc làm người xem nghĩ có thông báo thật, giảm hoặc bỏ.
3. Proof: vài timecode trước/sau, xem/đọc/nghe phân biệt, render cả hai tỉ lệ nếu yêu cầu. Không khẳng định đồng bộ lời từ ASR hoặc khung ảnh. Với UI, đừng tự phát âm thanh mặc định nếu không nằm trong brief; cung cấp trạng thái đọc được khi mute.

[W3C Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html) là tham chiếu khả năng tiếp cận, không phải preset motion. Với nội dung nháy chớp, đọc [WCAG Three Flashes](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) khi có liên quan; lấy mẫu rời không đủ xác nhận nháy. Skill chưa có phép thử chất lượng âm thanh trên dự án thật; giữ tầng hướng dẫn như quy trình kiểm, không tuyên bố đã có ngưỡng của An.


## Retest 21–30 · Các phản chứng cần nhớ

- **Tương phản theo nền tổng hợp:** lấy mẫu vùng mực xấu nhất sau crop/gradient; nếu chữ trắng không đủ tương phản, thử panel tối hoặc chuyển vị trí. Một phép thử A02 cho thấy nhiều pixel nền sáng không đạt ngưỡng 4,5:1 cho chữ trắng trong vùng dự kiến; plate làm tối toàn vùng qua phép tính, nhưng có thể che chi tiết. Con số opacity trong thử không phải mặc định. Với bảng màu thật, kiểm luôn accent, stroke, caption nhỏ và frame chuyển.
- **Dấu và Unicode là hai lỗi khác nhau:** mở export xem top/bottom ink bounds. Nếu NFC/NFD thể hiện khác ở khung thoáng, thử NFC cho lớp hiển thị khi được phép, giữ copy gốc/dữ liệu raw, xác minh hai dạng tương đương và kiểm lại bằng đúng font/renderer; không chuẩn hóa khóa dữ liệu hoặc nội dung chỉ định nguyên byte. Ví dụ Segoe UI ở bài thử hiện khác pixel ở hai dạng raw, khác với bộ Noto Sans cũ; không dùng một kết quả cho mọi font. Giãn box/mask để sửa clipping, không đổi dấu hay tự bỏ chữ. Với song ngữ, tách hai lớp/cụm, giữ nguyên tên và số–đơn vị; nếu quá dày, dùng track lựa chọn hoặc chia cue theo brief, không áp bốn dòng cho nơi chỉ cho hai.
- **Dấu thời gian theo output:** xác nhận display rotation và dạng ngang/dọc khi decode, không lấy width/height thô làm khổ hiển thị. Ánh xạ cue theo timestamp khi source và export khác fps. Sau chuyển đổi kiểm frame trước/tại/sau cut, scan liên tiếp qua vùng glitch (nhất là dissolve, flash và cross-fade) vì mẫu thưa có thể bỏ đúng một frame. Khi có lời dài bắc qua cut, kiểm cue theo audio thay vì ép mốc hình.
- **Player và audio phải đo đúng bản:** khi đổi đích phát, đo lại overlay ở bản đó; lưới giả lập chỉ là stress test. Kiểm track của **file giao**, không lấy audio nguồn thay cho track đầu ra. Nếu được giao mix, thử fold-down mono trên đoạn thoại và stem khi có thể; tín hiệu stereo nghe tốt chưa đảm bảo mono tốt. Khắc phục theo stem/routing đúng, không lật cực máy móc. Nếu chỉ đo RMS hoặc biết có audio, không nói đã nghe rõ.

