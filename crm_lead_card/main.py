import logging
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import Depends, FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from crm_lead_card.config import HOST, PORT
from crm_lead_card.database import Base, engine, get_db
from crm_lead_card.models import Lead
from crm_lead_card.schemas import LeadCreate, LeadOut

logger = logging.getLogger(__name__)

TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))


@asynccontextmanager
async def lifespan(_app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="CRM Lead Card", lifespan=lifespan)


@app.get("/", response_class=HTMLResponse)
def index(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        request,
        "index.html",
        {"api_base": f"http://{HOST}:{PORT}"},
    )


@app.get("/api/leads", response_model=list[LeadOut])
def list_leads(db: Session = Depends(get_db)) -> list[LeadOut]:
    leads = db.query(Lead).order_by(Lead.created_at.desc(), Lead.id.desc()).all()
    return [LeadOut.from_orm_lead(lead) for lead in leads]


@app.post("/api/leads", response_model=LeadOut, status_code=201)
def create_lead(payload: LeadCreate, db: Session = Depends(get_db)) -> LeadOut:
    lead = Lead(
        client_name=payload.client_name,
        phone=payload.phone,
        source=payload.source.value,
        responsible=payload.responsible.value,
        stage=payload.stage.value,
        tz_requested=payload.tz_requested,
    )
    db.add(lead)
    db.commit()
    db.refresh(lead)
    logger.info("Создан лид id={} name={}", lead.id, lead.client_name)
    return LeadOut.from_orm_lead(lead)


@app.post("/api/leads/webhook-log")
def webhook_log(payload: LeadCreate) -> dict:
    """Заглушка внешней CRM: принимает те же данные, что POST /api/leads."""
    logger.info("Webhook CRM (заглушка): {}", payload.model_dump())
    return {
        "status": "accepted",
        "message": "Данные получены заглушкой внешней CRM (реальная интеграция не требуется)",
        "payload": payload.model_dump(),
    }
