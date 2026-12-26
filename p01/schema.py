from typing import Literal, Optional
from pydantic import BaseModel, ConfigDict


class Criterion(BaseModel):
    model_config = ConfigDict(extra="forbid")  # field lạ = lỗi
    id: str
    statement: str
    type: Literal["functional", "non_functional"]
    source_quote: str
    testable: bool
    open_question: Optional[str]  # bắt buộc có mặt, được phép null


class Extraction(BaseModel):
    model_config = ConfigDict(extra="forbid")
    status: Literal["ok", "no_criteria"]
    criteria: list[Criterion]
    warnings: list[str]
