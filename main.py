import asyncio
import logging

from handlers import commands, echo, fsm_add_book
from config import bot, dp
from database import db


dp.include_router(router=commands.router_commands)
dp.include_router(router=fsm_add_book.router_fsm)
dp.include_router(router=echo.router_echo)



if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(db.create_tables())
    asyncio.run(dp.start_polling(bot))
