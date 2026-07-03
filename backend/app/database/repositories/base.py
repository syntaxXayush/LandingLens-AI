"""Generic async CRUD repository.

Repositories NEVER call session.commit(). The service layer owns all transactions.
Repositories only add(), flush(), and delete() — leaving commit/rollback to services.
"""

from typing import TypeVar, Generic, Type, Optional, List, Any
from sqlalchemy import select, func, delete as sa_delete
from sqlalchemy.ext.asyncio import AsyncSession

ModelType = TypeVar("ModelType")


class BaseRepository(Generic[ModelType]):
    """Base repository providing generic CRUD operations."""

    def __init__(self, model: Type[ModelType], session: AsyncSession):
        self.model = model
        self.session = session

    async def get_by_id(self, id: int) -> Optional[ModelType]:
        """Get a single record by its integer primary key."""
        result = await self.session.execute(
            select(self.model).where(self.model.id == id)
        )
        return result.scalar_one_or_none()

    async def get_all(
        self,
        skip: int = 0,
        limit: int = 100,
        order_by: Any = None,
    ) -> List[ModelType]:
        """Get all records with optional pagination and ordering."""
        stmt = select(self.model)
        if order_by is not None:
            stmt = stmt.order_by(order_by)
        stmt = stmt.offset(skip).limit(limit)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def count(self, *filters) -> int:
        """Count records, optionally filtered."""
        stmt = select(func.count(self.model.id))
        for f in filters:
            stmt = stmt.where(f)
        result = await self.session.execute(stmt)
        return result.scalar_one()

    async def create(self, obj_data: dict) -> ModelType:
        """Create a new record. Does NOT commit — service owns the transaction."""
        db_obj = self.model(**obj_data)
        self.session.add(db_obj)
        await self.session.flush()  # Assigns PK without committing
        return db_obj

    async def update(self, db_obj: ModelType, update_data: dict) -> ModelType:
        """Update an existing record. Does NOT commit."""
        for key, value in update_data.items():
            if hasattr(db_obj, key):
                setattr(db_obj, key, value)
        await self.session.flush()
        return db_obj

    async def delete(self, db_obj: ModelType) -> None:
        """Delete a record. Does NOT commit."""
        await self.session.delete(db_obj)
        await self.session.flush()

    async def bulk_create(self, items: List[dict]) -> List[ModelType]:
        """Create multiple records at once. Does NOT commit."""
        db_objs = [self.model(**item) for item in items]
        self.session.add_all(db_objs)
        await self.session.flush()
        return db_objs
