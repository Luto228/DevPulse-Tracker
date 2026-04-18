import asyncio

from aiogram import Bot, Dispatcher
from aiogram import F
from aiogram.filters import CommandStart
from aiogram.filters import Command
from aiogram.types import Message

from config import TOKEN
from config import OWNERID

bot = Bot(token = TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: Message):
    if message.from_user.username:
        await message.answer(f'Hi! {message.from_user.username}')
    else:
        await message.answer(f'Hi!{message.from_user.first_name}')

@dp.message(Command('MyId'))
async def UserId(message:Message):
    await message.answer(f'Your ID id {message.from_user.id}')

@dp.message(Command('GiveToken'))
async def TokenGive(message: Message):
    if message.from_user.id == OWNERID:
        await bot.send_message(OWNERID, TOKEN)
    else:
        await message.answer('dick to you')

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    try: 
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Exit')