from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

# Point FastAPI at the templates/ folder
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    # Render templates/index.html and return it as an HTML response
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/health")
async def health():
    # Simple health-check route — useful for Docker / load balancers
    return {"status": "ok"}
