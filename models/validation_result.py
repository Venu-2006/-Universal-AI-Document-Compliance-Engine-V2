from dataclasses import dataclass
from typing import Optional


@dataclass
class ValidationResult:

    rule_id: str

    category: str

    status: str

    severity: str

    expected: Optional[str] = ""

    actual: Optional[str] = ""

    evidence: Optional[str] = ""

    message: Optional[str] = ""

    page: Optional[int] = None