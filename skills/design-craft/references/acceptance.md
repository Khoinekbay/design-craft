# Acceptance cases for the agent

Use these on the actual artifact or as dry-run fixture briefs. A dry run is not live-agent evaluation. Return for each applicable case: artifact and size, exact observation, verdict (pass/fail/not checked), fix or next test.

| Input | Expected decision | Reject if |
| --- | --- | --- |
| Deck with title, compare, process, quiz and references, all centered in identical cards | Keep two intentionally repeated quiz pages; change grid and weight for compare/process, score diversity as set with 85/100 target for An; maintain type/margin system | Just recolors the cards, marks 85 without evidence, or forces every slide different |
| Generated slide looks good but writes “Châu Phong” without a mark; text must be editable | Keep the image if appropriate, remove erroneous lettering, set exact native title and test exported title | Leaves the typo, guesses an unrelated font, or falsely claims native text |
| Speaking face and bottom map/nameplate; render same sentence in wide and portrait | Independently move caption into free space; split “Từ bãi xe, / mình đi bộ vào động.” without breaking a word; check UI overlays and two sizes; keep complete cue under optional text accents | Uses same coordinates for both without proof, covers protected objects, treats captions as sync without verifying audio |
| A1 board has a strong hero at thumbnail, dimension labels tiny at final size | Keep clear primary focus, rework label geometry/text tier, export A1 and check a 100% scale crop | Uses thumbnail or fitted print to claim fine label legibility |
| Search/filter UI with an informative gradient and nested cards; network error after input | Retain contrast help if it works, simplify nested grouping not semantics, keep input on retry and test keyboard/error/empty | Bans gradient, discards data on failure, or uses Lighthouse score as proof of flow |
| A clip introduces a new tool in voice before the title tag switches | Inspect both at cut, re-time label at semantic cue or clear the previous label; preserve reading hold | Introduces a third text layer, assumes the clip tool list means dependencies are installed |

For rendering proof, capture before/after at the same content and size. For printed work name digital vs physical proof. For audio name machine transcript vs manual listening. For the general rubric see [An's note](review-rubric.md).


## Quy tắc kiểm hồi quy

Trước khi sửa, lưu một tình huống lỗi và một hành vi đúng cần giữ. Sau mỗi vá, chạy lại cả hai trong cùng dữ liệu/điều kiện. Lưu input, bản trước/sau, thông số chạy và kết quả có đếm; khi xong, chạy lại tất cả tình huống. Một bài thử tự dựng xác nhận cơ chế trong phạm vi đã thử, không phải đánh giá độc lập bật/tắt skill, nghiên cứu người dùng hay chứng nhận production. Không biến demo hoặc fixture đã pass thành điểm chấm toàn dự án.

