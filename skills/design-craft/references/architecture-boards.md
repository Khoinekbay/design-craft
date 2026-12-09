# Pano kiến trúc và bản in

## Bản đồ đọc hai khoảng cách
Ghi đầu bài/tỷ lệ/khổ/trật tự số tờ trước. Trên pano 1, người chưa biết dự án phải tìm được **ý chính, đường đến, bằng chứng tương ứng**: không cho render lớn làm lạc cửa vào hay để chuyện tiếp cận nằm rải giữa nhiều bảng. Chọn một đường đọc: 1 ảnh/diagram dẫn, nhóm bản vẽ liên quan, nhóm chi tiết/giải thích. Hero có thể là section khi tiết diện mới là lập luận, không mặc định render. Với hai tờ đặt cạnh nhau, đề mục, số bản vẽ và quy ước mặt cắt/north/datum phải cùng hệ; cấu trúc và bằng chứng được quyền đổi vai từng tờ.

### Bố trí bản vẽ
- Đặt mặt bằng với mặt cắt/bóc tách theo **quan hệ muốn kiểm**, không chỉ theo tỉ lệ vừa ô. Nếu tách sang tờ khác, ghi ký hiệu và mã truy ngược; giữ nhất quán hướng và đơn vị; không tự gán cao độ hướng Bắc, survey datum, đường thoát nước, biểu tượng kỹ thuật hay thước tỉ lệ chưa xác minh.
- Thu nhỏ có thể làm nét đọc sai. Thử line weight theo vai: đường cắt, silhouette, nét thấy, hatch, kích thước, chú thích. Nét hoặc text lên hình đậm hơn không có nghĩa đúng tại kích thước in; so đối chứng A4-100%.
- Nếu các ký hiệu/dimension chen nhau, tăng vùng bản vẽ, khoanh trích một chi tiết hoặc đổi mật độ chú thích trước khi giảm cỡ chữ. Nội dung kỹ thuật tốt không bù cho pano không đọc được và ảnh đẹp không bù cho thông số không kiểm.

### Ba phép kiểm khác loại
1. **Contact sheet:** nhìn thu nhỏ cả bộ, đánh dấu đường đọc, claim chính và bản vẽ giải thích; hai nhóm giống nhau là lặp có chủ ý hay thiếu phân cấp?
2. **PDF thật:** kiểm số trang và khổ theo brief (nếu A1 ISO: 594 × 841 mm hoặc đảo chiều), không giả định bố cục canvas là file xuất; mở glyph, crop, nhãn và scale bar. Nếu cuộc thi có điều khoản ẩn danh, so tờ/PDF/metadata và chỉ dùng mã theo brief.
3. **Ô 100%:** cắt vùng chữ nhỏ/legend/dimension ra trang A4 rồi in Actual size, không Fit. Đo một mốc biết trước để kiểm tỷ lệ. Ghi “digital proof” nếu chưa in; không báo “đọc được ở hiện trường” từ thumbnail.

Dò A/B minh họa trong HTML (mẫu nội bộ, không kèm tệp): bản B đặt tiếp cận lớn phía trên và plan/section bên nhau; chọn cho brief nói đường đi, không chứng minh đã tốt cho KHE THỞ hoặc mọi cuộc thi. Nếu mượn bản pano tác giả, dẫn đúng trang/chi tiết, không dùng một ảnh dự án thay cho pano đọc được.


## Phản chứng bản in

Kiểm **đường cắt + đầu mũi tên + thứ tự đầu mút** đối với cửa vào/điểm nhận biết; trùng ID không chứng minh hướng đúng. Kiểm MediaBox và một đoạn chuẩn đo được trên kết quả xuất/in là hai cổng độc lập. File A1 đúng kích thước vẫn có thể làm đoạn 100 mm co thành 90,88 mm; không dùng khổ giấy thay thước đo.

