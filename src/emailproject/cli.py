import argparse

from emailproject.graph import classify_email, email_reply, research_web
from emailproject.models import GmailMessage


def main() -> None:
    parser = argparse.ArgumentParser(description="Classify an email.")
    parser.add_argument("--sender", required=True, help="Email sender")
    parser.add_argument("--subject", required=True, help="Email subject")
    parser.add_argument("--body", required=True, help="Email body")
    args = parser.parse_args()

    result = classify_email(
        GmailMessage(sender=args.sender, subject=args.subject, body=args.body)
    )
    print(result.model_dump_json(indent=2))


def research_main() -> None:
    parser = argparse.ArgumentParser(description="Search the web with Tavily.")
    parser.add_argument("query", help="Focused topic to search for")
    args = parser.parse_args()

    result = research_web(args.query)
    print(result.model_dump_json(indent=2))


def reply_main() -> None:
    parser = argparse.ArgumentParser(description="Draft a reply to an email.")
    parser.add_argument("--sender", required=True, help="Email sender")
    parser.add_argument("--subject", required=True, help="Email subject")
    parser.add_argument("--body", required=True, help="Email body")
    args = parser.parse_args()

    result = email_reply(
        GmailMessage(sender=args.sender, subject=args.subject, body=args.body)
    )
    print(result.model_dump_json(indent=2))