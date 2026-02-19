from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select,delete,update,insert
from app.models.wallet import Wallet
import uuid

class WalletRepositories:


    def __init__(self, db:AsyncSession):
        self.db = db


    async def create_wallet(self)->Wallet:
        wallet = Wallet() 
        self.db.add(wallet)
        await self.db.commit()
        await self.db.refresh(wallet)
        return wallet


    async def get_wallet_by_id(self, id:uuid.UUID):

        stmt = (select(Wallet).where(Wallet.id == id).with_for_update())
        res = await self.db.execute(stmt)
        wallet = res.scalar_one_or_none()
        return wallet
    

    async def save(self):
        await self.db.commit()


    async def get_wallet_or_404(self, id:uuid.UUID):
        wallet = await self.get_wallet_by_id(id)
        return wallet



