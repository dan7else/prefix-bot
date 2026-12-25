from aiogram import Router, types
from aiogram.filters import Command
from aiogram.types import Message

import asyncio

router = Router()

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привет! Команды custom1, custom2 с префиксами \n& % !")

@router.message(Command("custom1", prefix="&%!"))
async def cmd_custom1(message: types.Message) -> None:
    await message.answer("Я понимаю твою команду!")


@router.message(Command("custom2", prefix ="&%!"))
async def cmd_custom2(message: types.Message) -> None:
    await message.answer("Эту тоже понимаю!")