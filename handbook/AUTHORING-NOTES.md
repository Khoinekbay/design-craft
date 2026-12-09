# Cách bộ skill này được xây

Đối chiếu tài liệu gốc ngày 07/12/2026. Phân biệt hướng dẫn CLI (adapter) với phần công việc thiết kế (skill) và đo đầu ra (eval).

| Tài liệu | Áp dụng vào bộ này |
| --- | --- |
| [OpenAI — Build Skills](https://learn.chatgpt.com/docs/build-skills), [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | Tên, mô tả có trường hợp dùng/không dùng; `AGENTS.md` giữ quy ước ở repo; `SKILL.md` chỉ có tuyến vào và các bước khó sai; reference nạp có chọn; không khai MCP bắt buộc. |
| [Anthropic — Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), [Claude Code skills](https://code.claude.com/docs/en/skills), [memory](https://code.claude.com/docs/en/memory) | Tách entry khỏi tài liệu chi tiết, có ca đánh giá và ngoại lệ, ghi bằng chứng trước khi tu sửa luật; `CLAUDE.md` chỉ điều phối, không import cả kho. |
| [Google — Gemini CLI skill best practices](https://geminicli.com/docs/cli/skills-best-practices/), [Agent Skills](https://geminicli.com/docs/cli/skills/), [GEMINI.md](https://geminicli.com/docs/cli/gemini-md/) | Reference là dữ liệu; hướng dẫn ngắn, rõ điều kiện nạp/thao tác, hỗ trợ nạp native; không ghi quyền mặc định hay giả thiết tất cả công cụ có trên Gemini. |
| [Agent Skills Specification](https://agentskills.io/specification) | Một folder đúng tên, có frontmatter `name` và `description`, dùng các thư mục `references` và `assets`, link tương đối; không thêm trường bắt buộc nhà cung cấp. |
| [Model Context Protocol](https://modelcontextprotocol.io/docs/getting-started/intro) và [OpenAI Skills & Plugins](https://learn.chatgpt.com/docs/skills-and-plugins) | Chỉ viết skill cho phương pháp. Cân nhắc MCP nếu thiếu interface dùng lại với app/kho/renderer và plugin khi cần phân phối gói nhiều khả năng. Không thiết kế một server chỉ để chứa Markdown. |

## Nguyên tắc bảo trì
- Thay một chỗ canonical, chạy lại validate, rồi stage bản CLI mới; không sửa riêng ba bản sao skill để chúng lệch nhau.
- Quy tắc có đo, lý do và ngoại lệ ở module. Tài liệu gốc đóng vai hỗ trợ; không bê cả repo hoặc kho 479 video. Khi thêm nguồn, mở đúng đoạn, gắn một quyết định và phép thử.
- Đừng coi pack “đã cài mọi CLI” hoặc “đã đánh giá hiệu quả” chỉ từ kiểm cấu trúc. Xem [kịch bản đánh giá](../skills/design-craft/references/evaluation.md).

