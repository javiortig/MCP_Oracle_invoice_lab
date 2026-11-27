import csv
from pathlib import Path
from fastapi import FastAPI, HTTPException, Query

app = FastAPI()
DATA = Path(__file__).parent / "data/sample"
FILES = {"invoices": "invoices.csv", "invoiceHolds": "holds.csv"}

@app.get("/{resource}")
def page(resource: str, offset: int = Query(0, ge=0),
         limit: int = Query(2, ge=1, le=100)):
    if resource not in FILES:
        raise HTTPException(404, "Recurso desconocido")
    with (DATA / FILES[resource]).open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    items = rows[offset:offset + limit]
    return {"items": items, "offset": offset,
            "hasMore": offset + len(items) < len(rows)}
