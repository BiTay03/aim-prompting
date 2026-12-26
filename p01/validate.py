"""Kiểm output: tầng 1 đúng schema, tầng 2 đúng luật nghiệp vụ. Schema đúng chưa chắc nội dung đúng."""
import sys
from pathlib import Path
from pydantic import ValidationError
from schema import Extraction

ROOT = Path(__file__).parent


def check(raw: str, document: str) -> list[str]:
    try:
        data = Extraction.model_validate_json(raw, strict=True)
    except ValidationError as e:
        return [f"schema: {e.errors()[0]['loc']} {e.errors()[0]['msg']}"]
    errors = []
    if (data.status == "ok") != bool(data.criteria):
        errors.append("R9: status không khớp criteria")
    for i, c in enumerate(data.criteria, 1):
        if c.id != f"AC-{i:02d}":
            errors.append(f"{c.id}: id không liên tục")
        if not c.source_quote or c.source_quote not in document:
            errors.append(f"{c.id}: R4 source_quote không có trong tài liệu")
        if c.testable != (c.open_question is None):
            errors.append(f"{c.id}: R6 testable và open_question mâu thuẫn")
    return errors


def main(out_dir: str = "outputs") -> int:
    passed = 0
    inputs = sorted((ROOT / "inputs").glob("*.txt"))
    for path in inputs:
        out = ROOT / out_dir / f"{path.stem}.json"
        errors = check(out.read_text("utf-8"), path.read_text("utf-8")) if out.exists() else ["thiếu file output"]
        passed += not errors
        print(path.stem, "PASS" if not errors else f"FAIL {errors}")
    print(f"{passed}/{len(inputs)} đạt")
    return 0 if passed == len(inputs) else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
