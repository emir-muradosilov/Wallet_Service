import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_create_wallet(client: AsyncClient):
    response = await client.post("/api/v1/wallets/create_wallet")
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert "balance" in data
    assert data["balance"] == 0

@pytest.mark.asyncio
async def test_deposit(client: AsyncClient):
    response = await client.post("/api/v1/wallets/create_wallet")
    wallet_id = response.json()["id"]

    response = await client.post(f"/api/v1/wallets/{wallet_id}/operation",
                                 json={"operation_type": "DEPOSIT", "amount": 1000})
    assert response.status_code == 200
    assert response.json()["balance"] == 1000

@pytest.mark.asyncio
async def test_withdraw_insufficient(client: AsyncClient):
    response = await client.post("/api/v1/wallets/create_wallet")
    wallet_id = response.json()["id"]

    response = await client.post(f"/api/v1/wallets/{wallet_id}/operation",
                                 json={"operation_type": "WITHDRAW", "amount": 500})
    assert response.status_code == 400
