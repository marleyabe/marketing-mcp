from pydantic import BaseModel, Field


class AccountRef(BaseModel):
    account_id: str = Field(description="Account ID")
    account_name: str = Field(description="Account display name")
    platforms: list[str] = Field(description="Active platforms, e.g. ['google','meta']")
