import argparse

from emailproject.graph import classify_email
from emailproject.models import GmailMessage


def main() -> None:
    parser = argparse.ArgumentParser(description="Classify an email.")
    parser.add_argument("--sender", required=True)
    parser.add_argument("--subject", required=True)
    parser.add_argument("--body", required=True)
    args = parser.parse_args()

    result = classify_email(
        GmailMessage(sender=args.sender, subject=args.subject, body=args.body)
    )
    print(result.model_dump_json(indent=2))
