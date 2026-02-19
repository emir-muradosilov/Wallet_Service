from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import async_get_db
from app.api.schemas.wallet import WalletOperationRequest, WalletResponse
from app.api.repositories.wallet import WalletRepositories
from app.api.services.wallet_service import WalletService
import uuid

router = APIRouter(prefix='/api/v1/wallets', tags=['Wallets'])


@router.post('/create_wallet', response_model=WalletResponse)
async def create_wallet(db:AsyncSession=Depends(async_get_db)):

    repo = WalletRepositories(db)
    wallet_service = WalletService(repo)
    
    wallet = await wallet_service.create_wallet()
    
    return {
        'id' : wallet.id,
        'balance':wallet.balance,
    }



@router.get('/{wallet_id}', response_model=WalletResponse)
async def get_balance(wallet_id:uuid.UUID, db:AsyncSession=Depends(async_get_db)):

    repo = WalletRepositories(db)
    wallet_service = WalletService(repo)

    wallet = await wallet_service.get_wallet(wallet_id)
    return WalletResponse(
        id = wallet.id,
        balance=wallet.balance
        ) 



@router.post('/{wallet_id}/operation')
async def operation(wallet_id:uuid.UUID, operation: WalletOperationRequest, db:AsyncSession=Depends(async_get_db)):
    
    repo = WalletRepositories(db)
    wallet_service = WalletService(repo)

    operation_type = operation.operation_type
    amount = operation.amount
    
    result = await wallet_service.operate(wallet_id, operation_type, amount)
    
    return result

