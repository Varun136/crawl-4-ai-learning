import json
import asyncio
from crawl4ai import (
    AsyncWebCrawler,
    CrawlerRunConfig,
    RegexExtractionStrategy,
    LLMConfig
)

from config import ECOMMERCE_STATIC
import os


llm_config = LLMConfig(
        provider='openai/gpt-4o',
        api_token=os.environ.get("api_key"),
        temperature=0.7,
        base_url=os.environ.get("base_url")
    )

async def get_pattern():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(ECOMMERCE_STATIC)
        html = result.fit_html
        description_pattern = RegexExtractionStrategy.generate_pattern(
            label="price",
            html=html,
            query="Product price",
            llm_config=llm_config,
        )
    print(description_pattern)

    return description_pattern

# The Best approach here is to cache this pattern with the website to reuse.
llm_pattern = asyncio.run(get_pattern())
llm_strategy = RegexExtractionStrategy(custom=llm_pattern)

prebuild_strategy = RegexExtractionStrategy(
    pattern = RegexExtractionStrategy.Url | RegexExtractionStrategy.Currency
)

async def extract_with_regex():
    # Create a strategy using built-in patterns for URLs and currencies
    

    config = CrawlerRunConfig(extraction_strategy=llm_strategy)

    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url=ECOMMERCE_STATIC,
            config=config
        )
        if result.success:
            data = json.loads(result.extracted_content)
            for item in data[:5]:  # Show first 5 matches
                print(f"{item['label']}: {item['value']}")
            print(f"Total matches: {len(data)}")

asyncio.run(extract_with_regex())