# Kiểm hồ sơ bàn giao

Chỉ dùng khi cần đối soát nhiều tệp hoặc tuyên bố kiểm đặc biệt; không bắt buộc với sửa nhỏ. Chạy từ gốc bộ skill:

```sh
python scripts/verify_handoff.py duong-dan/kiem.json duong-dan/thu-muc-ban-giao
```

```json
{
  "outputs": [
    {"path": "poster.pdf", "status": "ready", "claims": [
      {"kind": "static-visual-inspected", "evidence": {"kind": "viewed-export", "note": "Đã mở trang 1, kiểm chữ và vùng cắt."}}
    ]},
    {"path": "caption.png", "status": "pending", "claims": [], "reason": "Chưa có khung hình gốc."}
  ]
}
```

| Tuyên bố | Loại quan sát bắt buộc |
| --- | --- |
| `static-visual-inspected` | `viewed-export` |
| `physical-print-inspected` | `observed-physical-print` |
| `audio-verified` | `listened-audio` |
| `runtime-tested` | `ran-runtime` |
| `native-editability-verified` | `opened-native-file` |

Tệp được báo sẵn sàng phải có thật. Mỗi dòng chờ phải có lý do và không kèm tuyên bố đã kiểm. Công cụ không biết đầu ra nào bị bỏ khỏi bảng; đối soát bảng với brief trước. Nó không kiểm được quan sát có thật hay không, không mở phạm vi và không chứng nhận thiết kế đạt.
