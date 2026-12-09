# Clip bổ sung A04 · “21 repo làm UX/UI miễn phí”

**Nguồn:** video An chỉ trong Downloads, tên bắt đầu 1796657088844. SHA-256: A98E0D6B7B3DB9BC5BAD105B1BD0ACACBDED830B6FB1CDBCC061EB45D55C163B. Chưa xác minh URL bài đăng gốc. File 02:13.78, hiển thị dọc 480 × 848 sau xoay metadata; có track AAC. Không nhúng lại video vào gói skill.

| Mốc | Thấy trên hình | Cách dùng |
| --- | --- | --- |
| 00:00–00:20 | Cover có “21 repo”, bối cảnh cung đình và robot; dùng mảng sáng riêng cho số lớn. Ở 19.5s hình mới hiện bốn tầng, chưa phải toàn sơ đồ. | Một hình lớn + một con số dẫn mắt, nhưng đừng làm slide tổng kết từ đúng một frame chuyển động. Số sao và chữ “miễn phí” là lời trong clip, chưa kiểm. |
| 00:21–00:32 | Bước 1: bảng phác các khối và mũi tên, nhãn Excalidraw; sau đó mockup khối ảnh/chữ với GrapesJS. | Duyệt luồng và vùng nội dung ở mức phác trước khi chọn framework hoặc trau chuốt hình. |
| 00:33–00:53 | Bước 2: đổi đồng bộ các bảng/đèn; nhãn Style Dictionary, UnoCSS, daisyUI. | Tách quyết định màu/chữ khỏi cách biểu diễn ở code. Thử thay token vai trò rồi kiểm qua nhiều màn; không trộn mọi thư viện. |
| 00:55–01:08 | Bước 3: nhân vật đứng thành hàng, mỗi người mang một kiểu điều khiển; nhãn Chakra UI, React Aria, Base UI. Mantine xuất hiện ở caption mẫu. | Component có chức năng; chọn thư viện dựa trên stack, khả năng sửa hình, tương tác và bàn phím. Các cảnh là minh họa, không phải demo chạy thử. |
| 01:09–01:41 | Bước 4: minh họa lỗi form; các nhóm bảng/danh sách, upload, drawer, carousel, motion, icon, editor và sơ đồ. Nhãn đổi nhanh và có lúc lệch cue: ở 01:16.5 trên còn React Hook Form trong khi cue dưới đã nói TanStack Table; 01:37.5 trên còn Tiptap khi cue dưới đã gọi React Flow. | Nối công cụ với hành vi đang thiếu và kiểm trạng thái thành công/lỗi. Khi dựng explainer, đồng bộ nhãn với cue hữu nghĩa, không để một mốc gán nhầm tool. |
| 01:43–02:03 | Bước 5: Testing Library ở cảnh nhấn UI; Lighthouse thành hình hải đăng; cuối clip hiện lại thứ tự khung sườn → màu/chữ → linh kiện → tương tác → kiểm tra. | Kiểm hành vi thật và chỉ số ở hai lượt riêng. Điểm 38 là hình minh họa, không phải số đo dự án. |
| 02:03–02:13 | CTA giới thiệu danh sách link, sau đó màn kết TikTok; file không có danh sách link đầy đủ. | Không suy đủ 21 repo, số sao, chi phí, giấy phép hay link chỉ từ lời/CTA; không cần bình luận để lấy danh sách cho skill v0.1. |

**Quy tắc rút ra:** giữ nhãn chương và lớp phụ đề ở các vùng ổn định, đổi cảnh và đồ vật minh họa theo ý. Dùng hình ảnh để dẫn mắt, không để hình + chữ nghệ thuật + caption cùng tranh vai chính. Nếu nhãn và phụ đề xuất hiện cùng lúc, kiểm mốc chuyển ở cả 9:16 lẫn 16:9. Bản clip quan sát là dọc, chưa chứng minh bản ngang.

**Đối chiếu kỹ thuật:** [Style Dictionary: token](https://www.styledictionary.org/info/tokens/), [React Aria: hành vi/tùy biến](https://react-aria.adobe.com/), [Testing Library: kiểm theo cách dùng](https://testing-library.com/docs/guiding-principles/), [Lighthouse: audit tự động](https://developer.chrome.com/docs/lighthouse/overview/). Đã đọc tài liệu; chưa chạy các repo này trên sản phẩm của An.

## Đối chiếu lời và hình
Đã chạy nhận dạng giọng Việt cục bộ: 46 đoạn đến 02:10.68; đối chiếu các tên chính với nhãn hình (máy nhận nhầm cách viết nhiều tên). Dùng để xác nhận trình tự năm bước và mốc lời chuyển công cụ; không phải bản chép được nghe/duyệt thủ công.

Ba khung trích để review cá nhân: 00:31.5 · khung sườn (mẫu nội bộ, không kèm tệp), 01:16.5 · ranh nhãn/cue (mẫu nội bộ, không kèm tệp), 01:52.5 · audit (mẫu nội bộ, không kèm tệp). Nguồn là file An đưa; không xác minh quyền tái phân phối các khung ra ngoài project.
