# Botumi — чат-боты для бизнеса в Батуми

Сайт студии чат-ботов на трёх языках: грузинский (главная), русский, английский.

## Структура

| Путь | Что это |
| --- | --- |
| `site/index.html` | Главная страница на грузинском |
| `site/ru/index.html` | Русская версия |
| `site/en/index.html` | Английская версия |
| `build.py` | Генератор: все тексты, цены и контакты сайта лежат здесь |
| `site/demo/index.html` | Демо-бот для салона красоты: https://botumi.arrive.com.ge/demo/ |

## Как поменять текст, цены или контакты

1. Откройте `build.py` и измените нужные строки (контакты — в самом начале файла: `TG`, `WA`).
2. Запустите `python3 build.py` — страницы в папке `site/` пересоберутся.
3. Сохраните изменения в GitHub. Cloudflare обновит сайт сам.

## Публикация на Cloudflare через GitHub

1. [dash.cloudflare.com](https://dash.cloudflare.com) → **Workers & Pages** → **Create application** → **From Git repository**.
2. Подключите GitHub и выберите этот репозиторий.
3. Настройки: Project name **botlab**, Build command — пусто, Deploy command — оставить `npx wrangler deploy`.
   Папку сайта (`site/`) Cloudflare берёт из файла `wrangler.jsonc`.
4. **Deploy**. После каждого изменения в ветке `main` сайт обновляется автоматически.

Свой домен (.ge): проект в Cloudflare → **Custom domains** → **Set up a custom domain**.

## Контакты

- Telegram: [@zemskovandrei](https://t.me/zemskovandrei)
- WhatsApp: [+995 557 60 64 95](https://wa.me/995557606495)

Сайт: https://botumi.arrive.com.ge (старые адреса тоже работают: botlab.arrive.com.ge, botlab.zemskovandrei205.workers.dev)
