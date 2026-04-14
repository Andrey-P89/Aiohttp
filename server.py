import json

from db import init_orm, close_orm
from aiohttp import web
from db import Ad, Session
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError

app = web.Application()

async def orm_context(app: web.Application):
    print('start')
    await init_orm()
    yield
    await close_orm()
    print('stop')

@web.middleware
async def session_middleware(request: web.Request, handler):
    async with Session() as session:
        request.session = session
        response = await handler(request)
        return response


app.cleanup_ctx.append(orm_context)
app.middlewares.append(session_middleware)


def get_http_error(error_cls, message: str | dict | list):
    err_msg = {"error": message}
    err_msg = json.dumps(err_msg)
    err = error_cls(
        text = err_msg,
        content_type="application/json"
    )
    return err


async def add_ad(ad: Ad, session: AsyncSession):
    session.add(ad)
    try:
        await session.commit()
        await session.refresh(ad)
    except IntegrityError:
        raise get_http_error(web.HTTPConflict, message="user alredy exists")
    

class AdView(web.View):

    @property
    def session(self) -> AsyncSession:
        return self.request.session
    
    @property
    def ad_id(self) -> int:
        return int(self.request.match_info["ad_id"])
    
    async def get_ad(self):
        ad = await self.session.get(Ad, self.ad_id)
        if ad is None:
            error = get_http_error(web.HTTPNotFound, message="user not found")
            raise error
        return ad


    async def get(self):
        ad = await self.get_ad()
        return web.json_response(ad.dict)


    async def post(self):
        json_data = await self.request.json()
        ad = Ad(
            title=json_data['title'], 
            description=json_data['description'],
            owner_id=json_data['owner_id']
        )
        await add_ad(ad, self.session)
        return web.json_response(ad.id_dict)

    async def patch(self):
        json_data = await self.request.json()
        ad = await self.get_ad()
        if 'title' in json_data:
            ad.title = json_data['title']
        if 'description' in json_data:
            ad.description = json_data['description']
        await add_ad(ad, self.session)
        return web.json_response(ad.id_dict)


    async def delete(self):
        ad = await self.get_ad()
        await self.session.delete(ad)
        await self.session.commit()
        return web.json_response({"status": "deleted"})
    
app.add_routes(
    [
        web.post("/ads", AdView),
        web.get(r"/ads/{ad_id:\d+}", AdView),
        web.patch(r"/ads/{ad_id:\d+}", AdView),
        web.delete(r"/ads/{ad_id:\d+}", AdView),

    ]
)

web.run_app(app)

# if __name__ == '__main__':
#     print("Запускаю сервер...")
#     web.run_app(app, port=8080)
#     print("Сервер остановлен")