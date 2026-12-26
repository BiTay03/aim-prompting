"""Gọi LLM thật cho từng input, lưu nguyên văn câu trả lời vào runs/ rồi kiểm."""
import json
import os
import sys

from openai import OpenAI

from schema import Extraction
from validate import ROOT, main

client = OpenAI(
    base_url=os.environ.get("LITELLM_PROXY_URL", "http://localhost:4000/v1"),
    api_key=os.environ["LITELLM_API_KEY"],
)
MODEL = os.environ["MODEL"]  # tên model đã cấu hình trên proxy
STRICT = "--strict" in sys.argv  # bật Structured Output (tuỳ model có hỗ trợ)

system = (ROOT / "prompts/system.md").read_text("utf-8")
template = (ROOT / "prompts/user_template.md").read_text("utf-8")
(ROOT / "runs").mkdir(exist_ok=True)

for path in sorted((ROOT / "inputs").glob("*.txt")):
    # chặn tài liệu tự đóng thẻ để "thoát" ra khỏi vùng dữ liệu
    document = path.read_text("utf-8").replace("</document>", "</ document>")
    kwargs = {}
    if STRICT:
        kwargs["response_format"] = {
            "type": "json_schema",
            "json_schema": {"name": "extraction", "strict": True,
                            "schema": Extraction.model_json_schema()},
        }
    response = client.chat.completions.create(
        model=MODEL,
        temperature=0,  # một số reasoning model không nhận tham số này, khi đó hãy bỏ
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": template.replace("{document}", document)},
        ],
        **kwargs,
    )
    # KHÔNG sửa output trước khi kiểm, để đo đúng khả năng của prompt
    (ROOT / f"runs/{path.stem}.json").write_text(response.choices[0].message.content or "", "utf-8")

print(json.dumps({"model": MODEL, "strict": STRICT}))
sys.exit(main("runs"))
