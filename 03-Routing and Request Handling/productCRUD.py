
from fastapi import FastAPI, HTTPException, Query, Response
from pydantic import BaseModel, Field

app = FastAPI(title="Product Management CRUD API")

# Temporary database
products = {}

next_id = 1


# Request model
class ProductCreate(BaseModel):
    name: str = Field(min_length=2)
    category: str
    price: float = Field(gt=0)
    stock: int = Field(ge=0)


# Model for PUT
class ProductReplace(BaseModel):
    name: str = Field(min_length=2)
    category: str
    price: float = Field(gt=0)
    stock: int = Field(ge=0)


# Model for PATCH
class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2)
    category: str | None = None
    price: float | None = Field(default=None, gt=0)
    stock: int | None = Field(default=None, ge=0)


# Response model
class ProductResponse(ProductCreate):
    id: int


# Check duplicate products
def check_duplicate(data, exclude_id=None):
    for product_id, product in products.items():
        if product_id == exclude_id:
            continue

        if (
            product["name"].lower() == data["name"].lower()
            and product["category"].lower() == data["category"].lower()
        ):
            raise HTTPException(
                status_code=409,
                detail="Product already exists in this category"
            )


# 1. CREATE PRODUCT
@app.post(
    "/products",
    response_model=ProductResponse,
    status_code=201
)
def create_product(product: ProductCreate):

    global next_id

    data = product.model_dump()

    check_duplicate(data)

    product_id = next_id
    next_id += 1

    products[product_id] = {
        "id": product_id,
        **data
    }

    return products[product_id]


# 2. GET ALL PRODUCTS WITH SEARCH AND FILTER
@app.get("/products", response_model=list[ProductResponse])
def get_products(
    search: str | None = None,
    category: str | None = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100)
):

    result = list(products.values())

    if search:
        result = [
            p for p in result
            if search.lower() in p["name"].lower()
        ]

    if category:
        result = [
            p for p in result
            if p["category"].lower() == category.lower()
        ]

    return result[skip:skip + limit]


# 3. GET ONE PRODUCT
@app.get("/products/{product_id}", response_model=ProductResponse)
def get_product(product_id: int):

    if product_id not in products:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return products[product_id]


# 4. PUT - COMPLETE UPDATE
@app.put("/products/{product_id}", response_model=ProductResponse)
def replace_product(
    product_id: int,
    product: ProductReplace
):

    if product_id not in products:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    data = product.model_dump()

    check_duplicate(data, exclude_id=product_id)

    products[product_id] = {
        "id": product_id,
        **data
    }

    return products[product_id]


# 5. PATCH - PARTIAL UPDATE
@app.patch("/products/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    product: ProductUpdate
):

    if product_id not in products:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    # Only update supplied fields
    update_data = product.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="No update fields provided"
        )

    current_data = products[product_id].copy()
    current_data.update(update_data)

    # Validate complete updated product
    validated = ProductCreate.model_validate({
        key: current_data[key]
        for key in ["name", "category", "price", "stock"]
    })

    data = validated.model_dump()

    check_duplicate(data, exclude_id=product_id)

    products[product_id].update(data)

    return products[product_id]


# 6. DELETE PRODUCT
@app.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: int):

    if product_id not in products:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    del products[product_id]

    return Response(status_code=204)
