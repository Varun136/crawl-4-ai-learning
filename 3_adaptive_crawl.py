from crawl4ai import AsyncWebCrawler, AdaptiveCrawler, AdaptiveConfig, LLMConfig

import asyncio
from config import SCRAPING_SITE
import os


stat_config = AdaptiveConfig(
    strategy="statistical",
    confidence_threshold=0.8)

embedding_config = AdaptiveConfig(
    strategy="embedding",
    embedding_llm_config=LLMConfig(
        provider='openai/text-embedding-3-large',
        api_token=os.environ.get("api_key"),
        temperature=0.7,
        base_url=os.environ.get("base_url")
    )
)


async def main():
    async with AsyncWebCrawler() as crawler:
        # Create an adaptive crawler (config is optional)
        adaptive = AdaptiveCrawler(crawler, embedding_config)

        # Start crawling with a query
        result = await adaptive.digest(
            start_url=SCRAPING_SITE,
            query="Books to Scrape"
        )

        # View statistics
        adaptive.print_stats()

        # Get the most relevant content
        relevant_pages = adaptive.get_relevant_content(top_k=5)
        for page in relevant_pages:
            print(f"- {page['url']} (score: {page['score']:.2f})")


if __name__ == "__main__":
    asyncio.run(main())