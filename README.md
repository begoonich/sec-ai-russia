# ИИ-специалист по ИБ (Россия)

Автор: begoonich  
Цель: Анализ документов на соответствие ФСТЭК, ФСБ, ЦБ РФ, ГОСТам.

## Установка

### Вариант 1: На чистом Ubuntu Server 24.04
```bash
sudo apt update && sudo apt install -y python3-pip git
git clone https://github.com/begoonich/sec-ai-russia.git
cd sec-ai-russia
pip3 install -r requirements.txt
cp config/telegram_secrets.env.example config/telegram_secrets.env
# Заполните TELEGRAM_BOT_TOKEN в telegram_secrets.env
python3 src/integrations/telegram_bot.py &
python3 src/web/app.py &
python3 src/knowledge_base/pravo_updater.py &
```

### Вариант 2: В Docker
```bash
docker-compose up -d
```

## Функции
- Telegram-бот принимает PDF → проверяет подпись → анализ → отчёт СТО БР ИББС
- Автообновление базы с pravo.gov.ru каждые 24ч
- Веб-интерфейс для загрузки
- Интеграция с Jira (в разработке)
- Экспорт конфигурации MikroTik (в разработке)
