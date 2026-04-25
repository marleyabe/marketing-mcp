from pydantic import BaseModel, Field


class PerformanceDigest(BaseModel):
    platform: str = Field(description="google or meta")
    impressions: int
    clicks: int
    spend: float = Field(description="Total spend in account currency")
    conversions: float
    ctr: float = Field(description="Click-through rate (0-1)")
    cpc: float = Field(description="Cost per click")
    cpa: float | None = Field(default=None, description="Cost per acquisition")
    roas: float | None = Field(default=None, description="Return on ad spend")
