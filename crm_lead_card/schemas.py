from datetime import datetime

from pydantic import BaseModel, Field, field_validator

from crm_lead_card.models import (
    RESPONSIBLE_LABELS,
    SOURCE_LABELS,
    STAGE_LABELS,
    LeadResponsible,
    LeadSource,
    LeadStage,
)


class LeadCreate(BaseModel):
    client_name: str = Field(..., min_length=1, max_length=200)
    phone: str = Field(..., min_length=1, max_length=50)
    source: LeadSource
    responsible: LeadResponsible
    stage: LeadStage = LeadStage.NEW
    tz_requested: bool = False

    @field_validator("client_name", "phone", mode="before")
    @classmethod
    def strip_required(cls, value: object) -> object:
        if isinstance(value, str):
            return value.strip()
        return value

    @field_validator("client_name", "phone")
    @classmethod
    def not_blank(cls, value: str) -> str:
        if not value:
            raise ValueError("Поле обязательно для заполнения")
        return value


class LeadOut(BaseModel):
    id: int
    client_name: str
    phone: str
    source: LeadSource
    responsible: LeadResponsible
    stage: LeadStage
    tz_requested: bool
    created_at: datetime
    source_label: str
    responsible_label: str
    stage_label: str
    tz_requested_label: str

    model_config = {"from_attributes": True}

    @classmethod
    def from_orm_lead(cls, lead) -> "LeadOut":
        source = LeadSource(lead.source)
        responsible = LeadResponsible(lead.responsible)
        stage = LeadStage(lead.stage)
        return cls(
            id=lead.id,
            client_name=lead.client_name,
            phone=lead.phone,
            source=source,
            responsible=responsible,
            stage=stage,
            tz_requested=lead.tz_requested,
            created_at=lead.created_at,
            source_label=SOURCE_LABELS[source],
            responsible_label=RESPONSIBLE_LABELS[responsible],
            stage_label=STAGE_LABELS[stage],
            tz_requested_label="Да" if lead.tz_requested else "Нет",
        )
