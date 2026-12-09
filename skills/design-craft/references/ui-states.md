# UI: from flow to verified states

Use A04's sequence as a way to find missing work, not a mandatory dependency list. Keep current stack by default. Test one representative interactive slice before expanding to other screens.

1. **Structure:** write the primary task and the shortest normal flow; add error, empty, loading, success and recovery states. On a mock, mark what moves focus or updates a region. A hero demo is not a flow proof.
2. **Style system:** choose named roles (surface, text, accent, feedback, border; heading/body), numerical constraints (grid and gap, reading width, target sizes) and only the intended themes. Test one changed token on several states. Use Style Dictionary when tokens actually need compilation or cross-platform output; CSS variables may suffice for a small web page.
3. **Components:** select by behavior and styling requirements. If a component needs custom accessible interaction, inspect the app's existing primitives before adding a library; React Aria is one candidate. Reuse a styled component when it already supports the intended behavior and doesn't dominate the page's visual language. Do not add every package from a list; document the missing behavior before introducing one.
4. **Interaction:** make at least one meaningful state transition work in the artifact. For example, save form → error remains near wrong field → focus to first invalid field → retry preserves values → success is announced. Include keyboard and reduced-motion test if relevant. If upload, table, animation or editor is not required, omit the capability rather than showing a dummy.
5. **Anti-slop:** compare baseline vs one alternative on identical data. Remove ornamental wrappers before removing task grouping. Keep cards when they distinguish selectable objects, states or comparison units; keep a gradient when it makes text on an image readable. Gauge visual weight, not banned keywords. Style/texture is after flow, not a substitute.
6. **Proof:** test using visible labels/roles, keyboard focus, error and recovery; check real browsers at narrow and wide viewports, and screen-reader behavior when claimed. Test interaction separately from Lighthouse. A passing score, source read, DOM-stub result or screenshot cannot prove real-user usability or full accessibility. Report environment and what you actually ran.

Read [source notes](evidence.md) before treating any repo as proof, and [acceptance cases](acceptance.md) before handoff.


## Trường hợp ARCH OS · Kiểm dữ liệu và hồi phục trước phần nhìn

- **Vòng 1, ngữ nghĩa bộ lọc.** Tách phí dự thi khỏi điều kiện thanh toán bắt buộc; “không thu thêm” cho người đã thuê bao không phải miễn phí cho mọi người. Lọc theo trường đã xác minh, không theo từ khóa marketing hay danh sách ID; khi chưa chắc, ghi “chưa xác minh” và đừng lẫn vào nhóm miễn phí. Nhãn theo loại mốc đăng ký/nộp bài; không tự thêm giờ hoặc múi giờ.
- **Vòng 2, xác nhận bền vững.** Tách chưa lưu, đang lưu, đã lưu, và lỗi có thể thử lại. Nếu server/storage chưa ghi, không báo thành công. Giữ input/ID và lựa chọn; nút Thử lại làm lại đúng thao tác. Nếu có cập nhật lạc quan, định nghĩa rollback và kiểm cả khả năng mất phản hồi.
- **Vòng 3, đích focus khi phần tử biến mất.** Khi bỏ mục cuối hoặc lọc làm mất nút đang focus, đưa focus đến hành động hữu ích trong trạng thái rỗng; khi quay lại, khôi phục focus vào bộ lọc hoặc đích liên quan. Kiểm Tab/Enter qua chuỗi lỗi → thử lại → bỏ mục cuối ở viewport nhỏ/lớn, kiểm riêng screen reader nếu tuyên bố hỗ trợ.

