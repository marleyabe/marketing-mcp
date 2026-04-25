from typing import Literal

from pydantic import BaseModel, Field

from ads2u_mcp.schemas.budget import BudgetStatus
from ads2u_mcp.schemas.keywords import KeywordRow, SearchTermRow
from ads2u_mcp.schemas.performance import PerformanceDigest


class ReviewSignal(BaseModel):
    code: str
    severity: Literal["info", "warn", "critical"]
    message: str


class DailyReview(BaseModel):
    account_id: str
    period_start: str = Field(description="ISO date")
    period_end: str = Field(description="ISO date")
    performance: list[PerformanceDigest]
    budget: list[BudgetStatus] = Field(default_factory=list)
    top_campaigns: list[str] = Field(default_factory=list, description="Campaign names sorted by spend")
    top_keywords: list[KeywordRow] = Field(default_factory=list)
    wasted_search_terms: list[SearchTermRow] = Field(default_factory=list, description="High spend, zero conv")
    signals: list[ReviewSignal] = Field(default_factory=list)


class OptimizationSuggestion(BaseModel):
    kind: Literal["keyword_add", "negative_add", "bid_adjust", "budget_adjust", "creative_review"]
    rationale: str = Field(description="Short reason (1-2 sentences)")
    evidence: str = Field(description="Concrete metric snippet backing the suggestion")
    suggested_action: str = Field(description="Concrete action the operator can take")
    confidence: Literal["low", "medium", "high"] = "medium"
