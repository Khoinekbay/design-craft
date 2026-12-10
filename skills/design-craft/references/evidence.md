# Reference cards

The observations below come from previously reviewed examples. Local sheets and video are not redistributed here. If the source is unavailable, use the lesson as a hypothesis, not as independently verified evidence.

| ID / source and mốc | Observe | Use / exception / proof |
| --- | --- | --- |
| A01 · supplied motion sample, 00:08–14 | white script over a light center; accent baseline near Vietnamese marks | Move secondary cue or allocate a plate; if script carries no info it can stay stylistic. Compare quiet frame and motion edges when muted. |
| A02 · supplied speaker sample, 00:18–32 and 00:42–48 | small caption under chin, highlight in free space; later speaker left and text right | Route optional highlight around speaker but preserve full caption lane. Test independently in both ratios; only dọc verified in the source. |
| C112 · local report and reference sheet, 00:28.667–30.867 | line clipped in original frame | Rebreak by phrase rather than squeeze, and prove the whole glyph stays inside the rendered box. |
| C239 · local report, 00:16–18 and 00:28–30 | glowy intro resolves into cleaner Intel/PlayStation mark | Hold a clean mark after the effect. Two-second samples cannot verify flash safety or beat sync. |
| [A04 · 21 repo](A04-21-repo.md), 01:16.5 and 01:37.5 | header still names previous tool while bottom cue introduces next | Align label and cue at chapter boundaries; use visual anchors for type role. Review on-device. |
| [A04 · 21 repo](A04-21-repo.md), 01:43–02:03 | two distinct verification ideas and five-step visual recap | Make real behavior and automated scoring separate checks. Don't take an illustration as a metric. |

## Written or tested evidence
- [Google Fonts diacritics](https://googlefonts.github.io/gf-guide/diacritics.html) and [OpenType GPOS](https://learn.microsoft.com/en-us/typography/opentype/spec/gpos) explain glyph attachment. They do not establish that a specific export preserves marks. Earlier local Noto Sans sample matched NFC/NFD with enough room; both clipped with an intentional tight crop.
- [W3C Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow) gives the reflow criterion and exceptions. Test actual viewport and task; do not treat a screenshot as compliance.
- [DesignScape research](https://www.dgp.toronto.edu/~donovan/design/designscape.pdf) is evidence for considering layouts before refinement, not validation of a particular slide style. [Pentagram Citizen case](https://www.pentagram.com/work/citizen/story) is a practitioner reference, not a controlled comparison.
- [Style Dictionary](https://www.styledictionary.org/info/tokens/) implements portable tokens; [React Aria](https://react-aria.adobe.com/) is a candidate for behavior; [Testing Library](https://testing-library.com/docs/guiding-principles/) encourages tests close to user action; [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview/) runs automated audits. Source documentation read; these particular libraries were not run for this release.
- [Impeccable #1604](https://github.com/pbakaus/impeccable/issues/1604) concerns padded grid cells; [#881](https://github.com/pbakaus/impeccable/issues/881) and [PR #928](https://github.com/pbakaus/impeccable/pull/928) cover the separate historical gradient contrast issue. Verify the observed render before acting on the detector. The earlier prototype favored simpler grouping on the same synthetic content and passed DOM-stub checks, not real browser or user testing.


## Đối chứng A02 trong v0.2

Ảnh A/B giải mã từ bản render (mẫu nội bộ, không kèm tệp), tại 00:49.000 của clip A02: A còn cue cũ và nằm trên hình; B đã đổi cue và đưa ra vùng riêng. Bản ngang là dàn lại **cùng source dọc**, không phải footage ngang độc lập. Khi clip đã có chữ giải thích, thêm caption mới chỉ khi có nhiệm vụ riêng; nếu không, giữ bản gốc. Hình chứng minh bố cục và mốc đổi theo shot, không chứng minh khớp tiếng hay độ hiểu khi xem trên thiết bị thật.


- [Nghiên cứu Garner–Alley về slide giải thích](https://www.writing.engr.psu.edu/ae_comprehension.pdf) là bằng chứng cho thử một câu kết luận có hình hỗ trợ khi giảng ý kỹ thuật, không phải quy tắc cho bìa, quiz hay tài liệu tham khảo. Bản Singapore đối chứng tự dựng giữ cùng copy/ảnh trên 7 slide và kiểm PDF 16:9; chưa thử người xem hay chấm cả deck.
- [GOV.UK Error summary](https://design-system.service.gov.uk/components/error-summary/) và [thảo luận trải nghiệm #6252](https://github.com/alphagov/govuk-design-system/discussions/6252) gợi kiểm cả đường tới lỗi và việc thông báo lặp. Mẫu ARCH OS kiểm Tab/Enter sau lỗi lưu và vùng rỗng ở hai viewport; đây là mô phỏng, không phải site thật.


## Trùng mẫu không phải trùng file

Mở mục này khi nhiều clip, link hoặc bài viết được dùng để chứng minh cùng một quyết định. Ghi ba lớp riêng: **nguồn** (URL/ID và mốc), **mẫu thiết kế** (cùng site, dự án, mockup hay tài sản gốc) và **mức chứng cứ** (frame trình diễn, bản render độc lập, đo hay thử người dùng).

- So hình chính, câu headline/copy, trật tự khối và nhãn dự án. Nếu nhiều dấu hiệu khớp, gộp về một họ mẫu. Khác ID/SHA, khung quay, thứ tự montage, hoặc khổ trình diễn không làm họ đó độc lập. Cùng chủ đề hoặc cùng họ màu thì chưa đủ để gộp.
- Giữ tất cả link/mốc truy vết, chọn một mốc rõ nhất làm chính. Mốc khác chỉ bổ sung cho **câu hỏi nó làm rõ hơn**; chẳng hạn ảnh cận cho đọc chữ, khung hẹp cho thấy cách dàn ảnh. Không lấy khung hẹp quay lại làm bằng chứng website chạy responsive thật.
- Nếu chỉ giống asset và chưa biết có cùng site, ghi “nghi cùng họ”; không đếm là mẫu độc lập cho chính asset đó, nhưng vẫn ghi khác biệt bố cục quan sát được. Hai site khác nhau cũng không tự thành A/B; cần khóa brief và các biến khác nếu muốn quy nguyên nhân.

**Đối chiếu đã rà hình:** [clip dựng cà phê 00:10](https://www.tiktok.com/@hoanganh_thrive/video/7442646304112577810), [montage 00:06](https://www.tiktok.com/@hoanganh_thrive/video/7423752450265337096) và [khung laptop 00:30](https://www.tiktok.com/@hoanganh_thrive/video/7423389960637582599) dùng lại ly, headline và dải xanh chữ dọc. Đếm một họ hero cho nhận xét về màu/chữ; ba nguồn vẫn hữu ích cho ba góc nhìn. [Mẫu ngọc trai 00:47](https://www.tiktok.com/@hoanganh_thrive/video/7602495522116488455) và [montage 00:08](https://www.tiktok.com/@hoanganh_thrive/video/7674879437418007815) dùng cùng ảnh nhẫn và câu mở ở hai khung trình diễn; không đếm hai chứng cứ độc lập cho ảnh nhẫn. Không tái dùng logo hoặc ảnh nguồn.

