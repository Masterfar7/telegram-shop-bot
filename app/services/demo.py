from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert

from app.db.session import AsyncSessionLocal
from app.models import Item, ItemType, Order, OrderStatus, PaymentMethod, Purchase, User


async def seed_demo_catalog() -> None:
    items = [
        dict(id=-1, title="Шаблон лендинга", description="Демо-проект для вымышленной кофейни.",
             price_minor=29000, item_type=ItemType.DIGITAL),
        dict(id=-2, title="Шаблон Telegram-бота", description="Пример меню и сценария для вымышленной студии.",
             price_minor=49000, item_type=ItemType.DIGITAL),
        dict(id=-3, title="Разбор идеи", description="Пример услуги: консультация по вымышленному проекту.",
             price_minor=75000, item_type=ItemType.SERVICE),
    ]
    async with AsyncSessionLocal.begin() as db:
        await db.execute(insert(Item).values(items).on_conflict_do_nothing(index_elements=[Item.id]))


async def simulate_purchase(item_id: int, tg_id: int) -> bool:
    async with AsyncSessionLocal.begin() as db:
        item = await db.get(Item, item_id)
        if item is None or not item.is_visible or item.id not in (-1, -2, -3):
            return False

        user = await db.scalar(select(User).where(User.tg_id == tg_id).with_for_update())
        if user is None:
            return False
        existing = await db.scalar(
            select(Purchase.id).where(Purchase.user_id == user.id, Purchase.item_id == item_id).limit(1)
        )
        if existing is None:
            order = Order(
                user_id=user.id, item_id=item_id, amount_minor=item.price_minor,
                payment_method=PaymentMethod.CARD_RF, status=OrderStatus.PAID,
                buyer_tg_id=str(tg_id),
            )
            db.add(order)
            await db.flush()
            db.add(Purchase(order_id=order.id, user_id=user.id, item_id=item_id, delivery_info="Демо-покупка"))
        return True
