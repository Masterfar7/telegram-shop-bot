<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&amp;color=0:D97706,100:DB2777&amp;height=180&amp;section=header&amp;text=Telegram%20Shop%20Bot&amp;fontSize=38&amp;fontColor=ffffff&amp;fontAlignY=38" alt="" width="100%" />

  <h1>Telegram Shop Bot</h1>
  <p>Витрина в Telegram с оплатой через ЮKassa и веб-панелью управления.</p>

  <p>
    <img src="https://img.shields.io/badge/Python-D97706?style=for-the-badge&amp;logo=python&amp;logoColor=white" alt="Python" />
    <img src="https://img.shields.io/badge/aiogram-DB2777?style=for-the-badge&amp;logo=aiogram&amp;logoColor=white" alt="aiogram" />
    <img src="https://img.shields.io/badge/FastAPI-D97706?style=for-the-badge&amp;logo=fastapi&amp;logoColor=white" alt="FastAPI" />
    <img src="https://img.shields.io/badge/PostgreSQL-DB2777?style=for-the-badge&amp;logo=postgresql&amp;logoColor=white" alt="PostgreSQL" />
    <img src="https://img.shields.io/badge/Docker-D97706?style=for-the-badge&amp;logo=docker&amp;logoColor=white" alt="Docker" />
  </p>
</div>

## 👀 Обзор

<div align="center">
  <img src="docs/bot.png" alt="Telegram Shop Bot — превью проекта" width="380" />
</div>

## ✨ Возможности

| Покупателю | Администратору |
| --- | --- |
| Каталог, оформление заказа и переход к оплате | Управление товарами и просмотр заказов в веб-панели |
| Получение цифровых товаров после оплаты | История покупателей и чеков |
| Уведомления о заказе | Опциональная интеграция с «Мой налог» |

<details>
<summary>Скриншоты панели управления</summary>

| Панель | Заказы |
| --- | --- |
| ![Панель администратора](docs/admin.png) | ![Список заказов](docs/orders.png) |

</details>

## 🚀 Быстрый старт

Создайте `.env` в корне проекта по примеру ниже. Подставьте свои настройки Telegram, ЮKassa и панели администратора.

```dotenv
BOT_TOKEN=
YK_SHOP_ID=
YK_SECRET_KEY=
YK_RETURN_URL=
ADMIN_USERNAME=
ADMIN_PASSWORD=
```

```bash
docker compose up -d --build
```

Compose запускает PostgreSQL и FastAPI и передаёт приложению строку подключения к базе. API доступен на порту `8000`, панель — по пути `/admin/`. Для приёма вебхуков Telegram и ЮKassa нужен публичный HTTPS-адрес. Для локальной разработки с polling после запуска API можно запустить `python -m bot.run_bot` в окружении с зависимостями проекта.

## 🗂️ Структура

| Путь | Что внутри |
| --- | --- |
| `bot/` | Telegram-витрина, обработчики и webhook |
| `app/` | API, админка, оплата и выдача товаров |
| `alembic/` | Миграции PostgreSQL |
| `docs/` | Скриншоты бота и панели |
