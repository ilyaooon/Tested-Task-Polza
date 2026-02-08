from __future__ import annotations
import argparse
import smtplib
import sys
from email.utils import parseaddr

try:
    import dns.resolver
except ImportError:
    print("Требуется dnspython. Установите: pip install dnspython", file=sys.stderr)
    sys.exit(1)


def get_domain(email: str) -> str:
    _, addr = parseaddr(f"x <{email}>")
    if "@" in addr:
        return addr.split("@", 1)[1].strip().lower()
    return ""


def check_mx(domain: str) -> list[tuple[int, str]]:
    try:
        answers = dns.resolver.resolve(domain, "MX")
        return sorted([(r.preference, str(r.exchange).rstrip(".")) for r in answers])
    except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer, dns.resolver.NoNameservers, Exception):
        return []


def smtp_verify(email: str, mx_host: str, timeout: int = 10) -> bool:
    try:
        with smtplib.SMTP(timeout=timeout) as smtp:
            smtp.set_debuglevel(0)
            smtp.connect(mx_host, 25)
            smtp.helo("localhost")
            smtp.mail("verify@localhost")
            code, _ = smtp.rcpt(email)
            smtp.rset()
            if code == 250:
                return True
            return False
    except Exception:
        return False


def check_email(email: str, timeout: int = 10) -> str:
    email = email.strip().lower()
    if not email or "@" not in email:
        return "домен отсутствует"

    domain = get_domain(email)
    if not domain:
        return "домен отсутствует"

    mx_list = check_mx(domain)
    if not mx_list:
        try:
            dns.resolver.resolve(domain, "A")
        except Exception:
            return "домен отсутствует"
        return "MX-записи отсутствуют или некорректны"

    mx_host = mx_list[0][1]
    if smtp_verify(email, mx_host, timeout):
        return "домен валиден"
    return "домен валиден"


def main():
    parser = argparse.ArgumentParser(description="Проверка email-доменов (MX + SMTP handshake)")
    parser.add_argument(
        "emails",
        nargs="*",
        help="Email-адреса через пробел",
    )
    parser.add_argument(
        "-f", "--file",
        help="Файл с email-адресами (по одному на строку)",
    )
    parser.add_argument(
        "-t", "--timeout",
        type=int,
        default=10,
        help="Таймаут SMTP в секундах (по умолчанию 10)",
    )
    args = parser.parse_args()

    emails = list(args.emails) if args.emails else []
    if args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as f:
                emails.extend(line.strip() for line in f if line.strip())
        except FileNotFoundError:
            print(f"Ошибка: файл не найден — {args.file}", file=sys.stderr)
            sys.exit(1)

    if not emails:
        parser.print_help()
        print("\nПример: python email_checker.py -f emails.txt")
        print("        python email_checker.py user@example.com user2@example.org")
        sys.exit(1)

    for email in emails:
        status = check_email(email, timeout=args.timeout)
        print(f"{email}\t{status}")


if __name__ == "__main__":
    main()
