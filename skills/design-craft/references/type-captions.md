# Vietnamese type and video captions

## Set type by role
Use a readable body/caption face and separate display face only if it changes emphasis. Test uppercase Đ/đ, stacked dấu, NFC/NFD and rendering in the actual export pipeline (for example ĐƯỜNG TIẾP CẬN, KHE THỞ NON NƯỚC, Châu Phong). For motion inspect entry, stable hold and exit: some cuts only lose dấu while box bounds change. If both normalized forms clip, expand the text box, masks or bounds before blaming the font. Proof at native and small actual viewing size.

## Protect meaning and image independently
- Keep spoken caption as the complete meaning; layout/type accents can highlight but do not replace it. Use phrase breaks. Never split inside Vietnamese words, detach a proper-name component without need, or separate numbers from units across cues. If the line overflows, test a different location or cue break before shrinking.
- Draw protected boxes from actual shots: face/mouth, hands or demonstrated object, maps, product lettering and lower thirds. Check mobile app overlays for the actual distribution surface. Do not copy an ad safe-zone to an organic player.
- Lay out **16:9 and 9:16 separately** using same wording and footage where practical. Wide: try stable side space when the subject already occupies an edge. Portrait: test a protected region under or beside the face and break by phrase; no assumption that the bottom is safe. Avoid jumping lanes every cue; change only when it avoids a collision or follows a cut.
- Try a restrained local gradient or plate only if the relevant worst frames lose contrast and moving text would collide. Compare bright/dark and during transition. A decorative script word is acceptable when optional; if it conveys a fact, make it legible or repeat it in the stable caption.
- Verify reading muted at phone size, pause around transitions, scan for clipped marks, and when timing is part of the task listen and confirm speech/cue timing. If no audio was checked, report text/visual only.

See side-by-side visual example (mẫu nội bộ, không kèm tệp) and [source moments](evidence.md).


## Vòng 1 · Khi footage đã có chữ, không còn vùng an toàn

Khóa từng lớp trước khi di chuyển: nội dung nền đã cháy chữ, chủ thể, overlay phát và cue mới. Nếu chữ gốc đã truyền tải cùng lời, ưu tiên không nhân đôi. Khi phải thêm lớp (bản dịch, closed captions, hoặc bài thử), thử vùng độc lập: panel cạnh footage ở ngang, một dải riêng phía dưới footage ở dọc nhưng phía trên lớp điều khiển. Dùng cách này chỉ khi được phép reframe và nội dung gốc vẫn đọc được trong khung nhỏ hơn; nếu không, dùng track caption riêng hoặc bỏ layer trang trí. So cả độ đọc của phần hình bị thu nhỏ, không chỉ đếm va chạm. Ghi riêng phần bảo vệ do brief giả định và overlay nền tảng đã quan sát.

## Vòng 2 · Kiểm ranh đổi shot ở cấp frame

Khi cue thật sự đổi ý theo shot, xem khung cuối shot cũ và khung đầu shot mới, rồi so timebase của source và export. Nếu cue lệch, sửa timing trước khi thêm animation. Không mặc định đồng bộ mọi cue với hình cắt: lời kéo qua cut có thể cần giữ nguyên cue (J/L-cut); khi đó kiểm theo âm thanh. Nếu chỉ lấy mốc nhìn hoặc dùng câu diễn ý, ghi rõ đó là neo theo hình, không gọi là đã sync lời.

## Vòng 3 · Cỡ đọc thật và xuống dòng theo nghĩa

Đo hộp mực (kể cả dấu), không đo chỉ font-size khai báo. Kiểm dòng ở bề rộng phát nhỏ nhất mà brief nêu; dùng ngưỡng dự án nếu có, không lấy thông số thử làm chuẩn chung. Nếu chữ lọt hộp nhưng đọc yếu hoặc đứt cụm, khóa cụm nghĩa như “phụ đề”, “xuất hiện”, “dễ đọc”, rồi đổi bề rộng vùng chữ/cỡ và ngắt dòng chủ động. Dạng panel phụ có thể dùng ba dòng nếu mục tiêu, thời lượng và giới hạn kênh cho phép; nếu kênh chỉ cho hai dòng thì chia cue theo nghĩa hoặc đổi bố cục, không ép cỡ xuống. Dùng cùng nội dung để làm đối chứng; thử muted với người đọc nếu cần khẳng định mức độ hiểu.
