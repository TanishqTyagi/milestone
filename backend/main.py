from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from fastapi.middleware.cors import CORSMiddleware


from VINFO import vinfo

app = FastAPI()

origins = [
    "http://localhost:5173",   # Vite dev server (no trailing slash)
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class VinRequest(BaseModel):
    vin: str = Field(..., min_length=11, max_length=17)


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.post("/vin")
async def receive_vin(request: VinRequest):
    vin_number = request.vin.strip().upper()
    try:
        return await vinfo(vin_number)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"VIN decode failed: {e}")
