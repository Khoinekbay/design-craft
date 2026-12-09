# Tư duy sản phẩm và tương tác: thiết kế một đường đi làm được việc

Mở mô-đun này khi chưa chốt công việc chính, cấu trúc màn hình, hành vi điều khiển hoặc cách người dùng thoát lỗi. Nếu luồng đã chốt và chỉ cần chỉnh hình, dùng [UI states](ui-states.md) cho kiểm render. Không kéo cả quy trình vào việc sửa một nhãn đã rõ.

## 1. Chốt việc trước khi chọn màn

Bắt đầu bằng **tình huống → kết quả có thể quan sát → bằng chứng → phạm vi thử**. Không bắt đầu bằng “làm dashboard”, “cho AI dễ dùng” hay tên một component.

| Câu hỏi cần trả lời | Sản phẩm của quyết định | Khi nào chưa được chốt |
| --- | --- | --- |
| Người dùng đang ở lúc nào, cần làm xong việc gì? | “Sinh viên năm 3 còn ít thời gian, cần tìm một cuộc thi có thể nộp và không cần trả tiền.” | Chỉ có persona hay nhóm tuổi mà chưa có việc. Đánh dấu là giả thuyết nếu không có brief, log hoặc hành vi quan sát. |
| Người dùng ra quyết định bằng dữ kiện nào, và dữ kiện nào có thể làm họ chọn sai? | Phí thực trả, điều kiện dự thi, loại hạn và nguồn; tiêu đề hấp dẫn không thay được những trường này. | Nguồn chỉ nói “không thu phí bổ sung” nhưng còn điều kiện mua thuê bao. Không đổi trạng thái mơ hồ thành “miễn phí”. |
| Điều gì chứng minh họ làm xong? | Họ chọn được mục phù hợp, mở đúng thể lệ, lưu và tìm lại mục sau khi tải lại. | Chỉ có click vào nút, toast hay ảnh đẹp. Thành công trong UI khác thành công lưu dữ liệu khác tác động sản phẩm. |
| Việc gì không nằm trong lát cắt? | Nộp hồ sơ hộ, gợi ý AI, tài khoản, đồng bộ đa thiết bị: đều không cần để thử lọc và lưu. | Dùng tính năng ngoài phạm vi để che tuyến chính chưa làm được. |
| Cái giá nếu đoán sai? | Với nhãn thẩm mỹ, chọn một phương án dễ đảo; với phí/quyền/hạn hoặc dữ liệu không thể khôi phục, hỏi hoặc hiển thị giới hạn. | Quyết định có thể làm người dùng mất dữ liệu/thời hạn nhưng bị coi là một lựa chọn hình thức. |

Phân biệt quy trình **chưa biết nên làm gì** với **đã biết nhưng chưa biết bày ra sao**. Nếu chưa biết, phác 2 hướng làm việc thật sự khác nhau (ví dụ duyệt mọi mục theo hạn vs bắt đầu bằng bộ lọc điều kiện), giữ nguyên dữ liệu để so thao tác đầu, thời gian tìm, và ngõ cụt. Nếu đã chốt hướng, chỉ so vùng nhìn, thứ tự và thành phần. Bản sửa màn hiện có bắt đầu bằng hành vi đọc được từ code/sản phẩm hoặc bằng chứng người dùng, không làm lại flow vì preset. Khung Garrett phân biệt nhu cầu, phạm vi, cấu trúc, bộ khung và phần nhìn; đây là điểm định vị câu hỏi, không phải lộ trình waterfall hay chứng cứ một phương án thắng.

**Một câu metric sử dụng:** quan sát X qua kịch bản Y; so với Z; chỉ thành công nếu điều kiện cứng C đúng. Ví dụ “Ở màn 390 px, dùng phím tìm và mở mục vừa miễn phí vừa nhận sinh viên trước khi xem chi tiết; chọn đúng được tính, không tính bấm nhầm rồi quay lại.” Nếu chưa đo người, ghi “phép thử dự kiến”; số bước và độ tràn là chỉ báo kỹ thuật, không là thời gian thực hay mức hài lòng.

## 2. Ma trận chọn cấu trúc

| Tác vụ và dấu hiệu | Chọn mặc định có điều kiện | Đổi khi nào | Kiểm tra để bác bỏ |
| --- | --- | --- | --- |
| **Form:** nhập dãy trường theo thứ tự, nhất là màn hẹp | Một trục đọc/Tab, nhãn hiển thị ổn định, gợi ý sát trường. Đặt nhóm phụ cạnh nhau chỉ nếu người dùng hiểu như một giá trị (tháng/năm hoặc dòng ngắn liên quan), không làm thứ tự bàn phím lệch thứ tự nhìn. | Form dài cần nhóm/chặng nếu thứ tự phụ thuộc rõ. Để phần tóm tắt cạnh form chỉ khi hai vùng có vai trò độc lập; đừng biến form thành hai luồng nhập song song. | Điền rồi cố tình sai trường thứ hai; Tab, zoom/reflow và quay lại chặng trước, kiểm còn giá trị đã điền. |
| **Tìm kiếm:** người dùng nhớ từ khóa nhưng chưa biết mục nằm đâu | Ô tìm tên quen thuộc; giữ query cùng bộ lọc; không tóm tắt kết quả bằng “0” khi đang tải. Đưa đường xóa bộ lọc/đổi query vào vùng rỗng. | Tập nhỏ hoặc đối tượng rõ thì duyệt/lọc rẻ hơn autocomplete; chỉ thêm autocomplete nếu có dữ liệu gợi ý tốt, hỗ trợ phím và có cách thoát. | Gõ nhanh hai query, trả phản hồi query cũ sau query mới; đảm bảo bản mới thắng. Nếu tìm không dấu là yêu cầu, thử “nha o” và “nhà ở”, nhưng giữ dấu trong nhãn và nội dung gốc. |
| **Danh sách:** cân nhắc một mục hoặc so nhiều mục theo cùng thuộc tính | Danh sách/card khi mỗi mục là một đích độc lập; bảng có tiêu đề cột và đơn vị khi nhiệm vụ là so hạn, phí hoặc số liệu hàng loạt. Tách link mở chi tiết với nút lưu; không lồng control này trong control kia. | Màn nhỏ có ít trường: tóm tắt theo thứ tự nhiệm vụ. Bảng mang quan hệ thật có thể cần cuộn vùng bảng riêng; không ép cắt cột quan trọng để “không cuộn”. | Đặt cùng dataset: tìm mục rẻ nhất/hạn gần nhất, đổi sort, thao tác item rồi bảo toàn focus/scroll. Bác bỏ nếu một thiết kế buộc mở nhiều mục mới so được. |
| **Dashboard:** theo dõi, so sánh, hoặc thấy việc cần làm | Nêu kỳ đo, đơn vị, phạm vi, thời điểm cập nhật và chỉ số nào cần hành động. Chọn biểu đồ cho xu hướng/quan hệ, bảng cho tra số chính xác. Gắn mỗi cảnh báo với điều kiện hoặc đường đi tiếp. | Nếu chính việc là duyệt hồ sơ, mở danh sách công việc thay vì “tường KPI”. Không tô màu tăng/giảm tốt/xấu nếu dấu đó chưa có nghĩa nghiệp vụ. | Tắt màu hoặc xem bàn phím; phân biệt số 0, dữ liệu chưa có, và số liệu cũ. Đổi kỳ liên tiếp; đơn vị và tổng phải nhất quán với kỳ được chọn. |
| **Settings:** thay đổi sở thích hay ảnh hưởng quyền/dữ liệu | Toggle tự lưu chỉ khi đổi một giá trị nhỏ, có phản hồi và đảo ngược được; nhóm nhiều giá trị phụ thuộc vào một nút Lưu rõ phạm vi. Hiện chưa lưu và báo khi rời nếu mất thay đổi. | Tác vụ hệ trọng nên có mô tả kết quả cụ thể và cách hủy/khôi phục phù hợp; không tăng ma sát bằng hộp xác nhận giống nhau cho mọi thay đổi. | Đổi 2 trường rồi hủy, thử reload, lỗi ghi, và trường hợp tài khoản khác không có quyền. Không chỉ dựa vào ẩn nút để xem là đã chặn. |

Nguồn đối chiếu cho form: Baymard, How a Single-Column Layout Resolves the Issue, từ thử nghiệm checkout; nó giúp đặt giả thuyết về một trục nhập, không phải lý do cấm lưới nhiều cột cho mọi giao diện. GOV.UK Design System, Error Summary, có mẫu tóm tắt và link về trường; trao đổi #6252 cho thấy chi phí lặp thông báo trên đoạn ngắn. Cân nhắc độ dài form và khả năng tới lỗi, không bê nguyên hành vi hay giọng chữ cho mọi sản phẩm.

## 3. Hợp đồng dữ liệu quyết định hành vi

Trước khi nối UI, ghi cho mỗi trường quan trọng: **ý nghĩa; nguồn có quyền xác nhận; tập giá trị/khoảng; cách hiển thị chưa biết; quy tắc so sánh; thời điểm cũ**. Giữ giá trị nguồn và lớp diễn giải tách nhau khi có thể. Không lọc từ câu quảng cáo hay tên trường mơ hồ.

| Đầu vào mơ hồ hoặc lỗi | Cần giữ riêng | Hành vi an toàn | Fixture phá giả định |
| --- | --- | --- | --- |
| Phí 0 nhưng thuê bao trả phí | phí dự thi, điều kiện trả tiền, phạm vi áp dụng, trạng thái xác minh | Tiêu chí “không phải trả tiền” chỉ nhận bản ghi được xác minh đủ điều kiện; nếu hai thứ đều miễn phí nhưng cần tài khoản, vẫn nói rõ phải đăng ký tài khoản. | Phí 0 + thuê bao trả phí; tài khoản miễn phí; điều kiện chưa xác minh. |
| Hạn “01/03” hoặc chỉ có ngày | loại hạn, ngày, giờ nguồn, múi giờ nguồn, giờ chuẩn hóa chỉ khi đủ dữ kiện | Nhãn đăng ký và nộp bài tách riêng. Ngày-only vẫn là ngày-only; không tự gán 23:59, không xếp thứ tự chắc chắn giữa hai mốc thiếu giờ. | Hai hạn trên cùng một mục; nguồn chỉ có ngày; hai mốc cùng ngày ở hai múi giờ. |
| Bảng trống nhưng không rõ do đâu | không có dữ liệu gốc, không khớp bộ lọc, chưa có quyền, lỗi mạng | Một thông báo và đường đi được chọn theo nguyên nhân. Tránh nút “Xóa lọc” khi nguyên nhân là không được cấp quyền. | Cùng kết quả rỗng nhưng khác nguyên nhân; thông báo đúng và không tiết lộ dữ liệu không có quyền xem. |
| Bấm lưu nhiều lần / phản hồi đến muộn | ý định gần nhất, trạng thái đã cam kết, nhận dạng thao tác | Chặn lần bấm lặp khi thích hợp hoặc xử lý lặp an toàn. Bỏ phản hồi cũ khi nó còn có thể ghi đè ý định mới. Nếu cập nhật lạc quan thì đặt rollback và không làm mất input. | Hai lượt ngược thứ tự, reload khi đang chờ, thao tác lần hai trước khi lần đầu trả về. |
| Giá trị nguồn đổi trong lúc đang nhập | phiên bản dữ liệu đã mở vs mới nhất | Cho biết xung đột; không âm thầm ghi đè. Giữ phần chưa lưu, cho người dùng chọn tải mới hoặc xử lý xung đột theo mức rủi ro. | Thêm một bản cập nhật cùng record giữa mở và Lưu. |

Đừng “vá” sản phẩm bằng hard-code ID theo ví dụ: trong fixture ARCH OS danh sách 7 record cố định được gắn nhãn thủ công để đối chứng; khi làm thật, thêm dữ liệu có provenance và test một record mới chưa phân loại. Khi dữ liệu lỗi/thiếu, trình bày điều chưa biết thay vì giấu bằng màu hay fallback giống giá trị thật.

## 4. Hành vi: bốn quyết định trước khi render

1. **Ai có quyền làm gì, trên đối tượng nào?** Đặc tả quyền/tình trạng ở nơi xử lý tác vụ. Điều khiển ẩn chỉ thay trải nghiệm, không thay logic cho phép. Với quyền đọc nhiều mức, đừng tiết lộ vùng bị khóa qua số lượng hoặc nhãn trước khi biết giới hạn.
2. **Trạng thái nào là thông báo, trạng thái nào cần sự chú ý?** Tra cứu nền thường giữ focus trong ô nhập, chỉ báo count có chừng mực sau khi kết quả ổn định. Lỗi chặn một lượt gửi có thể đưa focus tới tóm tắt lỗi hoặc trường đúng; lỗi lưu cần một đích Thử lại và giữ draft. Đừng ném focus lên mọi toast; đừng dùng cả toast, banner và inline nói cùng câu nếu không có vai trò khác nhau.
3. **Nếu mục tiêu đang focus biến mất?** Ưu tiên mục liền kề cùng nghĩa; nếu hết, đi đến hành động hữu ích trong trạng thái rỗng; khi đóng chi tiết trả về điều khiển đã mở nếu còn. Bàn phím phải đọc theo thứ tự tác vụ, không theo thủ thuật thay thứ tự thị giác.
4. **Khi thiếu dữ kiện hoặc lỗi, hành động tiếp là gì?** Tách lỗi nhập (chỉ vướng trường cụ thể) và lỗi hệ thống (dữ liệu giữ nguyên, thử lại hoặc thoát). Từ ngữ có động từ và kết quả thật. Nếu không có đường phục hồi, nói rõ giới hạn thay vì bịa nút.

Làm được trước với phần tử HTML có ngữ nghĩa; chọn thư viện nếu thực sự cần quản lý bàn phím, popover, focus, locale hay trường phức tạp. Tab để đi giữa các điều khiển; đừng tự cưỡng chế phím mũi tên trên control native. Kiểm focus thấy được, gọi đúng tên/vai trò/trạng thái; kiểm riêng nơi cần phóng to, giảm chuyển động hay screen reader. Không suy ra accessibility từ một số đo Lighthouse.

## 5. Hai walkthrough ra quyết định

### ARCH OS: lọc → lưu → phục hồi

**Cùng dữ liệu, cùng CSS và thứ tự:** 7 bản ghi đánh dấu verified + accepting trong snapshot catalog 62 mục. Kiểm Edge headless tại 390 và 1280 CSS px bằng Enter/Tab. Mỗi hàng sau là một quyết định thêm dần, không phải làm mới toàn bộ màn.

| Vấn đề phát hiện | Quyết định đã thử | Bằng chứng và giới hạn |
| --- | --- | --- |
| Từ khóa miễn phí đưa ArchDaily vào cùng xFigura và iF, dù ArchDaily yêu cầu thuê bao. Nhãn “Hạn” chung làm mất ý. | Lọc theo điều kiện đã phân loại của mẫu; đưa submission thành “Hạn nộp hồ sơ”. | B còn 2 mục, A có 3 ở cả hai cỡ. Đã đối chiếu snapshot, không xác minh lại thể lệ. Hồi quy bản thật cần mục mới, giá chưa rõ và hai loại hạn. |
| Lỗi lưu giả lập nhưng A báo “Đã lưu”; bản ghi chỉ tồn tại trong bộ nhớ. | B giữ nút “Lưu”, chuyển tới thông báo lỗi; Tab tới Thử lại, Enter mới cập nhật và đọc được mục ở Đã lưu. | Đường bàn phím và DOM đã kiểm ở hai cỡ. Chưa xác minh lỗi API/storage thật, tranh chấp nhiều tab hay reload. |
| Bỏ lưu mục cuối xóa luôn nút đang giữ focus; lời báo đúng nhưng không có đường trở lại. | B chuyển focus đến “Xem tất cả cuộc thi”; Enter trả về 7 mục. | Đạt 6/6 tổ hợp 3 kịch bản × 2 viewport ở hồi quy B; chỉ là fixture tự dựng, không phải kết quả production, thử mù hay screen reader. |

Bài học không phải “màn danh sách nào cũng dùng card” hoặc “phải thêm alert”: **đúng ngữ nghĩa dữ liệu, đúng lời xác nhận, đúng đích hồi phục** là ba độc lập. Kết quả trên chứng minh các hành vi mẫu; không cho điểm thẩm mỹ và không suy ra kết quả cho cả sản phẩm.

### Form lưu hồ sơ: lỗi nhập không giống lỗi ghi

Chọn một hành trình có thể quan sát: điền tên + email → nhập sai → sửa được không mất tên → lần lưu đầu thất bại → thử lại còn hai giá trị → xác nhận thành công. Với 1 lỗi nhỏ thử inline (trường tự thấy, đọc được, focus đúng); với đoạn dài/nhiều lỗi dùng tóm tắt có link và thông báo cạnh trường. Khi server thất bại sau khi input hợp lệ, không đánh dấu email đỏ; hiển thị lỗi tác vụ và giữ draft. Bảo đảm thành công dựa trên xác nhận đúng và tên người dùng không yêu cầu nhập lại. Ca Edge trong audit sử dụng dữ liệu giả lập, đã xác minh lượt Tab/Enter và 2 viewport; không phải khảo sát người dùng. Áp cùng nguyên tắc cho settings nhiều trường: ghi trạng thái “Thay đổi chưa được lưu”, bật nút Lưu khi dirty, quá trình lưu lỗi giữ bản nháp; trường nhạy cảm có thể không được lưu trong trình duyệt, nên nêu rõ dữ liệu nào không bảo toàn được.

## 6. Kiểm và bàn giao

- **Dữ liệu:** kiểm ít nhất một bản hợp lệ, một cận biên, một thiếu/chưa xác minh; dùng đúng chữ và nguồn, không chỉ JSON ví dụ. Lỗi cứng gồm ý nghĩa sai, mất draft, gửi trùng, gọi thành công khi chưa có xác nhận, focus không tới hành động.
- **Tương tác:** dùng thiết bị/viewport phù hợp, chạy một luồng chính và một đường phục hồi bằng phím; nếu danh sách động, cố làm nút bị mất; nếu có request, thay thứ tự phản hồi; nếu hệ thống lưu trạng thái bền, reload rồi đọc lại. “Không thể kiểm” là kết quả, không phải pass.
- **Bằng chứng:** brief, dữ liệu đầu vào, đường đi, kích thước, state/focus trước–sau, artifact đang chạy và giới hạn. Những assertion đã chạy, ảnh render, đo người dùng và nhận xét gu là các cột khác nhau. Nếu chấm đối chứng thì giữ cùng nội dung, thiết bị, thời lượng và cách chấm, so đầu ra nhưng không gọi là mù nếu đã biết bản.
- **Quyết định cuối:** ưu tiên lỗi có thể làm người dùng chọn sai/hỏng việc hơn độ bóng. Nếu bố cục trông ít đặc sắc nhưng hoàn thành việc tốt, sửa tầng thị giác mà không phá điểm mạnh của luồng. Chuyển các phát hiện ổn định sang [ca nghiệm thu](acceptance.md); không viết lại toàn bộ dashboard chỉ vì một lỗi field.

### Nguồn và cấp bằng chứng

- Jesse James Garrett, *The Elements of User Experience*, phạm vi và liên hệ giữa các lớp: khung tư duy của tác giả, không phải số đo tác động.
- GOV.UK Design System, *Error Summary*, và thảo luận GitHub chính thức #6252: tài liệu mẫu và trao đổi thực hành, đọc kèm ngữ cảnh; không áp chính sách cụ thể của GOV.UK như yêu cầu chung.
- Baymard, *How a Single-Column Layout Resolves the Issue*: quan sát tác vụ checkout, chỉ dùng vì có câu hỏi thứ tự nhập tương tự.
- Ca ARCH OS và form audit nêu trên: thực nghiệm fixture cục bộ; không gọi là sức khỏe site thật. Nguồn để ra quyết định, không phải lý do bỏ kiểm trên đầu ra.


## Phản chứng sản phẩm sau 10 ca browser

- **Dữ liệu:** thử giá trị “0 thực”, null, dữ liệu cũ và trạng thái chưa xác minh; không thay null bằng 0 hoặc bỏ dấu nguồn. Một nhiệm vụ phải mô tả được khi nào mục miễn phí, mốc ngày-only và loại hạn còn thiếu. Không lấy từ khóa marketing đơn giản để định loại.
- **Search đua phản hồi:** khi query gần nhất trả trước query cũ, không cho kết quả cũ ghi đè. Phân biệt không khớp / đang tải / lỗi / không có quyền; mỗi trạng thái có bước tiếp khác nhau. Kiểm bằng phản hồi lên sai thứ tự; bản mô phỏng không xác minh backend.
- **Lưu/cancel:** dựng thử reject→retry và reload có lưu bền, giữ draft khi lỗi và chỉ báo đã lưu sau ghi thành công. Cancel phải đúng scope: không trừ draft của trường khác hoặc thay dữ liệu gốc.
- **Compare/reflow:** sau khi cuộn tới cột cuối ở màn hẹp, người dùng còn thấy tên hàng đang so hoặc một dấu liên kết đọc được. Sticky key chỉ khi không che nội dung; vùng cuộn chỉ thêm tab stop khi cần và phải cuộn bàn phím được. So điều đúng ở màn rộng không tự suy từ CSS chung.

