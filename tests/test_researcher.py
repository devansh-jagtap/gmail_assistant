import os
import unittest
from unittest.mock import patch

from emailproject.graph import research_web
from emailproject.models import WebResearch


class ResearcherTests(unittest.TestCase):
    def test_research_web_returns_tavily_results(self) -> None:
        response = {
            "results": [
                {
                    "title": "Example result",
                    "url": "https://example.com/article",
                    "content": "Relevant facts.",
                    "score": 0.9,
                }
            ]
        }
        with (
            patch.dict(os.environ, {"TAVILY_API_KEY": "test-key"}),
            patch("emailproject.agents.researcher.load_dotenv"),
            patch("emailproject.agents.researcher.TavilyClient") as client_class,
        ):
            client_class.return_value.search.return_value = response

            result = research_web("  latest research  ")

        self.assertEqual(
            result,
            WebResearch(
                query="latest research",
                results=[
                    {
                        "title": "Example result",
                        "url": "https://example.com/article",
                        "content": "Relevant facts.",
                        "score": 0.9,
                    }
                ],
            ),
        )
        client_class.return_value.search.assert_called_once_with(
            query="latest research",
            search_depth="basic",
            max_results=5,
            include_answer=False,
            include_raw_content=False,
        )

    def test_research_web_rejects_empty_query(self) -> None:
        with self.assertRaisesRegex(ValueError, "must not be empty"):
            research_web("  ")

    def test_research_web_requires_api_key(self) -> None:
        with (
            patch.dict(os.environ, {}, clear=True),
            patch("emailproject.agents.researcher.load_dotenv"),
        ):
            with self.assertRaisesRegex(RuntimeError, "TAVILY_API_KEY"):
                research_web("news")


if __name__ == "__main__":
    unittest.main()
