from datetime import datetime
from enum import Enum

from sqlalchemy import Boolean, DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column

from crm_lead_card.database import Base


class LeadSource(str, Enum):
    COLD = "cold"
    WARM = "warm"


class LeadResponsible(str, Enum):
    LIDORUB = "lidorub"
    MOP = "mop"


class LeadStage(str, Enum):
    NEW = "new"
    QUALIFIED = "qualified"
    CONSULTATION = "consultation"
    REJECTED = "rejected"


SOURCE_LABELS = {
    LeadSource.COLD: "Холодный",
    LeadSource.WARM: "Тёплый",
}

RESPONSIBLE_LABELS = {
    LeadResponsible.LIDORUB: "Лидоруб",
    LeadResponsible.MOP: "МОП",
}

STAGE_LABELS = {
    LeadStage.NEW: "Новый лид",
    LeadStage.QUALIFIED: "Квалифицирован",
    LeadStage.CONSULTATION: "Назначена консультация",
    LeadStage.REJECTED: "Отказ",
}


class Lead(Base):
    __tablename__ = "leads"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    client_name: Mapped[str] = mapped_column(String(200))
    phone: Mapped[str] = mapped_column(String(50))
    source: Mapped[str] = mapped_column(String(20))
    responsible: Mapped[str] = mapped_column(String(20))
    stage: Mapped[str] = mapped_column(String(30), default=LeadStage.NEW.value)
    tz_requested: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        server_default=func.now(),
    )
