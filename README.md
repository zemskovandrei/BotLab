# BotLab — чат-боты для бизнеса в Батуми

Сайт студии чат-ботов на трёх языках: грузинский (главная), русский, английский.

## Структура

| Путь | Что это |
| --- | --- |
| `site/index.html` | Главная страница на грузинском |
| `site/ru/index.html` | Русская версия |
| `site/en/index.html` | Английская версия |
| `build.py` | Генератор: все тексты, цены и контакты сайта лежат здесь |
| `demo/salon-bot.html` | Демо-бот для салона красоты (открывается в браузере) |

## Как поменять текст, цены или контакты

1. Откройте `build.py` и измените нужные строки (контакты — в самом начале файла: `TG`, `WA`).
2. Запустите `python3 build.py` — страницы в папке `site/` пересоберутся.
3. Сохраните изменения в GitHub. Cloudflare обновит сайт сам.

## Публикация на Cloudflare Pages через GitHub

1. [dash.cloudflare.com](https://dash.cloudflare.com) → **Workers & Pages** → **Create application** → **Pages** → **Connect to Git**.
2. Выберите этот репозиторий.
3. Настройки сборки:
   - Framework preset: **None**
   - Build command: оставить пустым
   - Build output directory: `site`
4. **Save and Deploy**. После каждого изменения в ветке `main` сайт обновляется автоматически.

Свой домен (.ge): проект в Cloudflare → **Custom domains** → **Set up a custom domain**.

## Контакты

- Telegram: [@zemskovandrei](https://t.me/zemskovandrei)
- WhatsApp: [+995 557 60 64 95](https://wa.me/995557606495)
