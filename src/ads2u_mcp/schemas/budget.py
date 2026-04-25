from typing import Literal

from pydantic import BaseModel, Field


class BudgetStatus(BaseModel):
    platform: Literal["google", "meta"]
    monthly_budget: float
    currency: str
    spent_mtd: float | None = Field(default=None, description="Spent month-to-date")
    pct_consumed: float | None = Field(default=None, description="Budget consumed (0-1)")
    days_elapsed_pct: float | None = Field(default=None, description="Month elapsed (0-1)")
    pace_flag: str | None = Field(default=None, description="on_pace | over_pace | under_pace")
    active: bool = True
