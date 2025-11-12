from typing import Any, Callable, Dict, Awaitable
from aiogram import BaseMiddleware
from aiogram.types import Message, TelegramObject

from antisihrbot.keyboards.diffrent import check_subscription_kb
from antisihrbot.lexicon.ru import LEXICON_RU


class SubscriptionMiddleware(BaseMiddleware):
    async def __call__(self,
                        handler: Callable[[Message, Dict[str, Any]], Awaitable[Any]],
                        event: Message,
                        data: Dict[str, Any]) -> Any:
        chat_member = await event.bot.get_chat_member(chat_id='@aaskhb', user_id=event.from_user.id)

        text = LEXICON_RU['/start'] + '\n\nПодпишитесь на канал, чтобы пользоваться нашим ботом'

        if chat_member.status == 'left':
            await event.bot.send_message(
                chat_id=event.chat.id,
                text=text,
                reply_markup=check_subscription_kb()
            )
        else:
            return await handler(event, data)