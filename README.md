# Тестовое задание — Polza Outreach Engine

Содержимое:

- **Часть 1:** скрипт проверки email-доменов (MX + SMTP handshake)
- **Часть 2:** скрипт отправки текста из .txt в Telegram
- **Часть 3:** архитектура на 1200 email для аутрича
- **Часть 4:** блиц — AI-стек

---

## Требования

- Python 3.9+
- Зависимости: `pip install -r requirements.txt`

---

## Часть 1. Проверка email-доменов

**Файл:** `email_checker.py`

**Что делает:** принимает список email-адресов, проверяет MX-записи домена и выполняет SMTP handshake (проверка существования ящика без отправки письма). Выводит для каждого адреса один из статусов:

- **домен валиден**
- **домен отсутствует**
- **MX-записи отсутствуют или некорректны**

**Запуск:**

```bash
# Установка зависимостей
pip install -r requirements.txt

# Список адресов аргументами
python email_checker.py user1@example.com user2@example.org

# Список из файла (один email на строку)
python email_checker.py -f emails.txt

# Файл + таймаут SMTP (секунды)
python email_checker.py -f emails.txt -t 15
```

**Пример файла `emails.txt`:**
```
user@example.com
test@gmail.com
```

---

## Часть 2. Отправка текста в Telegram

**Файл:** `telegram_sender.py`

**Что делает:** читает текст из указанного .txt файла и отправляет его в выбранный приватный чат через Telegram-бота. UI не требуется.

**Подготовка:**

1. Создать бота через [@BotFather](https://t.me/BotFather), получить токен.
2. Узнать ID чата (например, переслать боту сообщение из нужного чата и вызвать `getUpdates` у API, или использовать бота вроде @userinfobot в личке и взять свой id).
3. (Опционально) Создать файл `.env` в папке проекта по образцу `.env.example` и указать в нём `TELEGRAM_BOT_TOKEN` и `TELEGRAM_CHAT_ID` — тогда при запуске с путём к файлу аргументы `-t` и `-c` не нужны.

**Запуск:**

```bash
pip install -r requirements.txt

# Если есть .env с TELEGRAM_BOT_TOKEN и TELEGRAM_CHAT_ID — достаточно:
python telegram_sender.py message.txt

# Или переменные окружения (Windows — cmd)
set TELEGRAM_BOT_TOKEN=123456:ABC...
set TELEGRAM_CHAT_ID=-1001234567890
python telegram_sender.py message.txt

# Переменные окружения (Windows — PowerShell)
$env:TELEGRAM_BOT_TOKEN="123456:ABC..."
$env:TELEGRAM_CHAT_ID="-1001234567890"
python telegram_sender.py message.txt

# Аргументами
python telegram_sender.py message.txt -t "123456:ABC..." -c "-1001234567890"

# Другая кодировка файла
python telegram_sender.py message.txt --encoding cp1251
```

---

## Часть 3. Архитектура

Описание архитектуры для обслуживания 1200 email-адресов аутрича — в файле **`ARCHITECTURE.md`**.

---

## Часть 4. Блиц — AI-стек

Ответы на вопросы про IDE, модели, MCP и cursor rules — в файле **`BLITZ_AI_STACK.md`**.

---