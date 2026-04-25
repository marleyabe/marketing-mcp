from pydantic import BaseModel, Field


class KeywordRow(BaseModel):
    keyword: str = Field(description="Keyword text")
    match_type: str
    campaign: str
    ad_group: str
    impressions: int = 0
    clicks: int = 0
    spend: float = 0.0
    conversions: float = 0.0
    roas: float | None = None


class SearchTermRow(BaseModel):
    term: str
    campaign: str
    matched_keyword: str | None = None
    impressions: int = 0
    clicks: int = 0
    spend: float = 0.0
    conversions: float = 0.0
    roas: float | None = None
