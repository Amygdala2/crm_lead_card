import uvicorn

from crm_lead_card.config import HOST, PORT


def main() -> None:
    uvicorn.run(
        "crm_lead_card.main:app",
        host=HOST,
        port=PORT,
        reload=False,
    )


if __name__ == "__main__":
    main()
