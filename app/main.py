from app.db.base import Base
from app.db.seed import create_products_seed
from app.db.session import engine
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes.users import router as users_router
from app.api.routes.products import router as products_router
from app.api.routes.auth import router as auth_router


Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)
create_products_seed()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['*'],
    allow_headers=['*']
)

app.include_router(users_router)
app.include_router(products_router)
app.include_router(auth_router)


@app.get('/')
def getHome():
    return {'answer': 'Endpoint is worked'}
