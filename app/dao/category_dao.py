from sqlalchemy.orm import Session
from app.models.category import Category
from app.schemas.category import CategoryCreate


class CategoryDAO:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, category_id: int) -> Category | None:
        return self.db.query(Category).filter(Category.id == category_id).first()

    def get_by_name(self, name: str) -> Category | None:
        return self.db.query(Category).filter(Category.name == name).first()

    def get_all(self) -> list[Category]:
        return self.db.query(Category).all()

    def create(self, category_data: CategoryCreate) -> Category:
        new_category = Category(**category_data.model_dump())
        self.db.add(new_category)
        self.db.commit()
        self.db.refresh(new_category)
        return new_category

    def delete(self, category: Category) -> None:
        self.db.delete(category)
        self.db.commit()