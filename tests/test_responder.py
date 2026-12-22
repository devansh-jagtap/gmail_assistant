import os
import unittest
from unittest.mock import patch

from emailproject.graph import email_reply
from emailproject.models import (
    EmailClassification,
    EmailReply,
    EmailReplyBody,
    GmailMessage,
    WebResearch,
    WebSearchResult,
)


class ResponderTests(unittest.TestCase):
    def test_reply_graph_uses_email_and_optional_context(self) -> None:
        email = GmailMessage(
            sender="sender@example.com",
            subject="Project update",
            body="Here is the latest project update.",
        )
        expected = EmailReply(
            to=email.sender,
            body="Thanks for sharing the details.",
        )
        classification = EmailClassification(
            label="important",
            reason="This contains a project update.",
        )
        research = WebResearch(
            query="project update",
            results=[
                WebSearchResult(
                    title="Project status",
                    url="https://example.com/status",
                    content="The project is on schedule.",
                    score=0.9,
                )
            ],
        )

        with (
            patch.dict(os.environ, {"OPENAI_API_KEY": "test-key"}),
            patch("emailproject.graph.load_dotenv"),
            patch("emailproject.agents.responder.ChatOpenAI") as chat_openai,
        ):
            chat_openai.return_value.with_structured_output.return_value.invoke.return_value = (
                EmailReplyBody(body=expected.body)
            )

            result = email_reply(email, classification, research)

        self.assertEqual(result, expected)
        self.assertEqual(result.to, email.sender)
        messages = (
            chat_openai.return_value.with_structured_output.return_value.invoke.call_args.args[
                0
            ]
        )
        self.assertIn(email.subject, messages[1].content)
        self.assertIn(classification.reason, messages[1].content)
        self.assertIn(research.query, messages[1].content)


if __name__ == "__main__":
    unittest.main()
