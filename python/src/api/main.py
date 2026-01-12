from dotenv import load_dotenv
from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from routers import ingredients_router, inventory_router, diagnostics_router, sensors_router

load_dotenv()
app = FastAPI(
    title="Smart Fridge API",
    description="API to manage inventory and ingredients catalog.",
    version="1.0.0",
)
app.include_router(ingredients_router)
app.include_router(inventory_router)
app.include_router(diagnostics_router)
app.include_router(sensors_router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
