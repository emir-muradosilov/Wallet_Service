from fastapi import FastAPI



app = FastAPI(debug=True)



# подключение
from .urls.route import router as router
from app.api.wallets import router as wallet
app.include_router(router)
app.include_router(wallet)


# запуск проекта
if __name__ == '__main__':
    import uvicorn
    uvicorn.run(host='127.0.0.1',port='8083', reload=True)


