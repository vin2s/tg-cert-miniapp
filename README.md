# Telegram Mini App — Подарочный сертификат OZON

Интерактивная открытка-сертификат для Telegram Mini App: 3D-переворот при нажатии, код активации с копированием, новогодняя мелодия и взрывы фейерверков.

- **Mini App (GitHub Pages):** https://vin2s.github.io/tg-cert-miniapp/

## Запуск бота (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
# Вставь токен бота от @BotFather и свой код сертификата в .env
python bot.py
```

## Как сменить код сертификата
- Либо в `.env` в переменной `CERT_CODE` (передастся в Mini App через `?code=...`)
- Либо прямо в `index.html` в объекте `CONFIG.code`
