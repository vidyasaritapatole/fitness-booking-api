from fastapi import FastAPI
from .database import engine
from .models import Base
from .routers import user
from .routers import classes
from .routers import booking




app = FastAPI(
    title="Fitness Studio Booking API",
    version="1.0.0"
)

# 👇 This creates all tables in the database
Base.metadata.create_all(bind=engine)

app.include_router(user.router)
app.include_router(classes.router)
app.include_router(booking.router)




@app.get("/")
def home():
    return {"message": "Fitness Booking API Running 🚀"}
