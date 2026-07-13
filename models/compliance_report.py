from dataclasses import dataclass, field
from typing import List


@dataclass
class ComplianceReport:

    overall_score: float

    status: str

    executive_summary: str

    recommendations: List[str] = field(default_factory=list)

    results: List = field(default_factory=list)

    statistics: dict = field(default_factory=dict)