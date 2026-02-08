import argparse
import os
import sys

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  

try:
    import requests
except ImportError:
    print("Требуется requests. Установите: pip install requests", file=sys.stderr)
    sys.exit(1)

ENV_BOT_TOKEN = "TELEGRAM_BOT_TOKEN"
ENV_CHAT_ID = "TELEGRAM_CHAT_ID"
TELEGRAM_API_SEND = "https://api.telegram.org/bot{token}/sendMessage"


def load_text(path: str, encoding: str = "utf-8") -> str:
    with open(path, "r", encoding=encoding) as f:
        return f.read()

def send_to_telegram(text: str, bot_token: str, chat_id: str, timeout: int = 30) -> bool:
    url = TELEGRAM_API_SEND.format(token=bot_token)
    payload = {
        "chat_id": chat_id,
        "text": text,
        "disable_web_page_preview": True,
    }
    response = requests.post(url, json=payload, timeout=timeout)
    data = response.json()
    if not data.get("ok"):
        raise RuntimeError(data.get("description", response.text))
    return True


def main():
    parser = argparse.ArgumentParser(
        description="Отправка текста из .txt файла в Telegram-чат через бота",
    )
    parser.add_argument(
        "file",
        nargs="?",
        help="Путь к .txt файлу с текстом",
    )
    parser.add_argument(
        "-t", "--token",
        default=os.environ.get(ENV_BOT_TOKEN),
        help="Токен бота (или переменная TELEGRAM_BOT_TOKEN)",
    )
    parser.add_argument(
        "-c", "--chat",
        default=os.environ.get(ENV_CHAT_ID),
        help="ID чата (или переменная TELEGRAM_CHAT_ID)",
    )
    parser.add_argument(
        "--encoding",
        default="utf-8",
        help="Кодировка файла (по умолчанию utf-8)",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=30,
        help="Таймаут запроса в секундах",
    )
    args = parser.parse_args()

    path = args.file
    if not path:
        parser.print_help()
        print("\nПример: python telegram_sender.py message.txt")
        print("        Токен и chat_id можно задать в .env (TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID)")
        print("        или: set TELEGRAM_BOT_TOKEN=... TELEGRAM_CHAT_ID=...  (Windows)")
        print("        или: export TELEGRAM_BOT_TOKEN=... TELEGRAM_CHAT_ID=...  (Linux/Mac)")
        sys.exit(1)

    if not args.token or not args.chat:
        print(
            "Укажите токен бота и chat_id: -t/--token и -c/--chat, или .env / переменные TELEGRAM_BOT_TOKEN и TELEGRAM_CHAT_ID",
            file=sys.stderr,
        )
        sys.exit(1)

    try:
        text = load_text(path, encoding=args.encoding)
    except FileNotFoundError:
        print(f"Файл не найден: {path}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Ошибка чтения файла: {e}", file=sys.stderr)
        sys.exit(1)

    try:
        send_to_telegram(text, args.token, args.chat, timeout=args.timeout)
        print("Сообщение отправлено в Telegram.")
    except Exception as e:
        print(f"Ошибка отправки: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
