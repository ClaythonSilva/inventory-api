from pydantic import BaseModel, ConfigDict, Field


class ProductBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=150, examples=["Teclado Mecânico"])
    price: float = Field(..., gt=0, description="Preço deve ser maior que zero", examples=[350.90])
    stock: int = Field(..., ge=0, description="Estoque não pode ser negativo", examples=[15])
    category_id: int = Field(..., gt=0, examples=[1])


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: str | None = Field(None, min_length=2, max_length=150)
    price: float | None = Field(None, gt=0)
    stock: int | None = Field(None, ge=0)
    category_id: int | None = Field(None, gt=0)


class ProductResponse(ProductBase):
    id: int

    model_config = ConfigDict(from_attributes=True)