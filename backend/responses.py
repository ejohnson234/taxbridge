"""Public read models. Amounts remain fixed-point strings."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict


class CompanyEngagement(BaseModel):
    id: int
    company: int
    name: str
    reference: str
    created: datetime
    year: int


class Taxpayer(BaseModel):
    id: int
    name: str
    reference: str
    year: int
    scope: str
    facts: str


class Research(BaseModel):
    id: str
    name: str
    year: int
    version: int
    status: str
    requires: str
    authority: str
    verified: None
    url: str


class History(BaseModel):
    id: int
    created: datetime
    event: str
    batch: int


class Totals(BaseModel):
    debits: str
    credits: str
    net: str
    positive: str
    negative: str
    permanent: str
    temporary: str
    bridge: str


class Snapshot(BaseModel):
    model_config = ConfigDict(extra="allow")
    revision: int
    profile: Taxpayer
    batch: int
    filename: str
    digest: str
    rows: list[dict]
    entries: dict[str, dict]
    totals: Totals
    mapped: int
    issues: list[str]
    limitations: list[str]
    rules: list[Research]
    status: str
    time: str
    event: str


class Recognition(BaseModel):
    income: str
    expenses: str
    result: str


class Workspace(BaseModel):
    recognition: Recognition | None
    profile: Taxpayer
    state: Snapshot | None
    history: list[History]
