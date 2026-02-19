from sqlalchemy.orm import Mapped, mapped_column

from datetime import datetime
from sqlalchemy import DateTime, func, BigInteger
from app.models.base import Base

from sqlalchemy.dialects.postgresql import UUID as PG_UUID
import uuid

class Wallet(Base):
    __tablename__='wallet'
    id:Mapped[uuid.UUID] = mapped_column(PG_UUID(as_uuid=True),primary_key=True, default=uuid.uuid4,)
    balance:Mapped[int] = mapped_column(BigInteger, default=0, nullable=False,)
    created_at:Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)





