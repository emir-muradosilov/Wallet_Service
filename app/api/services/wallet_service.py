
from app.api.repositories.wallet import WalletRepositories
from app.api.schemas.wallet import OperationType
from fastapi import HTTPException, status
import uuid



class WalletService:

    def __init__(self, repo:WalletRepositories):
        self.repo = repo


    async def operate(self, wallet_id:uuid.UUID, operation_type, amount:int):

        wallet = await self.repo.get_wallet_by_id(wallet_id)

        if not wallet:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Wallet not found')
        
        if operation_type == OperationType.WITHDRAW:

            if wallet.balance < amount:
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Insufficient funds')
            wallet.balance -= amount
        
        elif operation_type == OperationType.DEPOSIT:
            wallet.balance += amount
        
        await self.repo.save()

        return wallet

    
    async def get_wallet(self, id:uuid.UUID):
        wallet = await self.repo.get_wallet_by_id(id)

        if not wallet:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Wallet not found')
        
        return wallet


    async def create_wallet(self):
        result = await self.repo.create_wallet()
        return result


