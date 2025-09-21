from fastapi import FastAPI
from routers import park

app = FastAPI()
app.include_router(park.router)