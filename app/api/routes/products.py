from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy import CursorResult, select, delete, update, func
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.product import Product
from app.schemas.product import CreateProduct, ResponseProduct, UpdateProduct, PaginatedProducts

router = APIRouter(prefix='/products')


@router.get('/', response_model=PaginatedProducts)
def get_product(
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=3, ge=1),
    db: Session = Depends(get_db)
):
    stmt_count = select(func.count()).select_from(Product)
    total = db.scalar(stmt_count)

    offset = (page - 1) * limit

    stmt = select(Product).limit(limit).offset(offset)
    product_db = db.scalars(stmt).all()

    return {"total": total, "items": product_db}


@router.get('/{product_id}', response_model=ResponseProduct)
def get_product(product_id: int, db: Session = Depends(get_db)):
    stmt = select(Product).where(Product.id == product_id)
    product = db.scalar(stmt)

    if product is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Product not found')

    return product


@router.post("/", response_model=ResponseProduct, status_code=status.HTTP_201_CREATED)
def create_product(body: CreateProduct, db: Session = Depends(get_db)):
    new_product = Product(**body.model_dump())

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    stmt = delete(Product).where(Product.id == product_id)
    result: CursorResult = db.execute(stmt)

    if result.rowcount == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Product not found')

    db.commit()

    return None


@router.patch("/{product_id}")
def update_product(product_id: int, body: UpdateProduct, db: Session = Depends(get_db)):
    body = body.model_dump(exclude_none=True)

    if not body:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='No data provided for update'
        )

    stmt = update(Product).where(Product.id == product_id).values(**body)
    result: CursorResult = db.execute(stmt)

    if result.rowcount == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Product not found')

    db.commit()

    return {
        'message': 'Product created successfully'
    }
