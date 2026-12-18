
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Hesabchi")


@app.get("/api/health")
def health():
    return {"ok": True}


app.mount("/", StaticFiles(directory="static", html=True), name="static")
