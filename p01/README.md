# P01: Instruction & context design

Bài toán: trích acceptance criteria từ tài liệu yêu cầu ra JSON.

## Cấu trúc

| Đường dẫn                | Vai trò                                                                  |
| ------------------------ | ------------------------------------------------------------------------ |
| prompts/system.md        | System prompt: vai trò, rule kèm lý do, định dạng output (tĩnh)          |
| prompts/user_template.md | Dữ liệu trong <document>, nhiệm vụ trong <task> (động)                   |
| schema.py                | Schema Pydantic                                                          |
| validate.py              | Kiểm schema và luật R4, R6, R9, id                                       |
| run.py                   | Gọi LLM qua LiteLLM Proxy, lưu vào runs/                                 |
| inputs/                  | 5 ca: rõ ràng, tiếng Việt văn xuôi, mơ hồ, không có AC, prompt injection |
| outputs/                 | 5 output mẫu                                                             |

## Nguồn của output mẫu

outputs/ do Claude soạn trong chat theo các rule của prompt, CHƯA phải kết quả chạy run.py qua API.

## Chạy

    pip install openai pydantic
    python validate.py            # kiểm outputs/
    export LITELLM_PROXY_URL=... LITELLM_API_KEY=... MODEL=...
    python run.py                 # chỉ dùng prompt
    python run.py --strict        # thêm Structured Output

## Giới hạn

- validate.py không biết có bỏ sót AC hay statement diễn giải sai không. Phần này cần người đọc.
- Thẻ XML và R8 giảm rủi ro prompt injection, không chặn tuyệt đối.
- 5 ca là quá ít để kết luận tỉ lệ đạt 90%.

outputs/ là kết quả em chạy thủ công bằng model<5.6Luna>, dán system prompt
và tài liệu chung trong một tin nhắn. Chưa chạy run.py qua API.
