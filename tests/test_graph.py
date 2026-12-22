import unittest
from unittest.mock import patch

from emailproject.agents.classifier import classify_email_node
from emailproject.graph import email_graph
from emailproject.models import EmailClassification, GmailMessage


class EmailGraphTests(unittest.TestCase):
    def test_graph_returns_classifier_result(self) -> None:
        expected = EmailClassification(label="important", reason="Needs a reply.")
        with patch(
            "emailproject.agents.classifier.ChatOpenAI"
        ) as chat_openai:
            chat_openai.return_value.with_structured_output.return_value.invoke.return_value = expected

            result = email_graph.invoke(
                {
                    "email": GmailMessage(
                        sender="sender@example.com",
                        subject="Please review",
                        body="Could you review this?",
                    )
                }
            )

        self.assertEqual(result["classification"], expected)

    def test_classifier_node_uses_email_from_shared_state(self) -> None:
        expected = EmailClassification(label="spam", reason="Unsolicited promotion.")
        with patch(
            "emailproject.agents.classifier.ChatOpenAI"
        ) as chat_openai:
            chat_openai.return_value.with_structured_output.return_value.invoke.return_value = expected

            result = classify_email_node(
                {
                    "email": GmailMessage(
                        sender="offers@example.com",
                        subject="A special offer",
                        body="Buy now",
                    )
                }
            )

        self.assertEqual(result, {"classification": expected})


if __name__ == "__main__":
    unittest.main()
