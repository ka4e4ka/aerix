from aiogram import Router, types
from aiogram.utils.keyboard import InlineKeyboardBuilder
import os
from lectures import LECTURES, read_lecture

router = Router()


@router.callback_query(lambda c: c.data == "lecture1_module1")
async def lecture1_module1(callback: types.CallbackQuery):
    text = read_lecture("lecture1_module1")
    builder = InlineKeyboardBuilder()
    builder.button(text="➡️ Далі: Модуль 2", callback_data="lecture1_module2")
    await callback.message.answer(text, parse_mode="HTML", reply_markup=builder.as_markup())
    await callback.answer()


@router.callback_query(lambda c: c.data == "lecture1_module2")
async def lecture1_module2(callback: types.CallbackQuery):
    text = read_lecture("lecture1_module2")
    builder = InlineKeyboardBuilder()
    builder.button(text="➡️ Далі: Модуль 3", callback_data="lecture1_module3")
    await callback.message.answer(text, parse_mode="HTML", reply_markup=builder.as_markup())
    await callback.answer()


@router.callback_query(lambda c: c.data == "lecture1_module3")
async def lecture1_module3(callback: types.CallbackQuery):
    text = read_lecture("lecture1_module3")
    pdf_path = "data/lectures/l1/1_intro.pdf"
    await callback.message.answer(text, parse_mode="HTML")
    if os.path.exists(pdf_path):
        await callback.message.answer_document(types.FSInputFile(pdf_path))
    await callback.answer()
