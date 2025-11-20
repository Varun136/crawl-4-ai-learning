from crawl4ai import CosineStrategy, AsyncWebCrawler
from config import ECOMMERCE_STATIC
import asyncio

strategy = CosineStrategy(
    semantic_filter="product descripition",    # Target content type
    word_count_threshold=10,             # Minimum words per cluster
    sim_threshold=0.3,                    # Similarity threshold
)


async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=ECOMMERCE_STATIC,
            extraction_strategy=strategy
        )

        content = result.extracted_content
        print(content)

asyncio.run(main())
