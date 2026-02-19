from pydantic import BaseModel, Field, ConfigDict
from enum import Enum
import uuid


class OperationType(str, Enum):
    DEPOSIT : str = 'DEPOSIT'
    WITHDRAW : str = 'WITHDRAW'


class WalletOperationRequest(BaseModel):
    operation_type: OperationType
    amount : int = Field(gt=0)


#class WalletResponse(BaseModel):
#    balance: int


class WalletResponse(BaseModel):
    id: uuid.UUID
    balance: int

    model_config = ConfigDict(from_attributes=True)

