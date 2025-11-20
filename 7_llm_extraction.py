import os
import asyncio
import json
from pydantic import BaseModel, Field
from typing import List
from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig, CacheMode, LLMConfig
from crawl4ai import LLMExtractionStrategy

from config import ECOMMERCE_STATIC

class Product(BaseModel):
    name: str
    price: str
    description: str

async def main():
    # 1. Define the LLM extraction strategy

    llm_config = LLMConfig(
        provider='openai/gpt-4o',
        api_token=os.environ.get("api_key"),
        temperature=0.7,
        base_url=os.environ.get("base_url")
    )
    llm_strategy = LLMExtractionStrategy(
        llm_config = llm_config,
        schema=Product.model_json_schema(), # Or use 
        extraction_type="schema",
        instruction="Extract all product objects with 'name', 'price' and 'description' from the content.",
        chunk_token_threshold=1000, # If your page is large, you might exceed your LLM’s context window. chunk_token_threshold sets the approximate max tokens per chunk
        overlap_rate=0.0,
        apply_chunking=True,
        input_format="markdown",   # or "html", "fit_markdown"
        extra_args={"temperature": 0.0, "max_tokens": 800}
    )

    # 2. Build the crawler config
    crawl_config = CrawlerRunConfig(
        extraction_strategy=llm_strategy,
        cache_mode=CacheMode.BYPASS
    )

    # 3. Create a browser config if needed
    browser_cfg = BrowserConfig(headless=True)

    async with AsyncWebCrawler(config=browser_cfg) as crawler:
        # 4. Let's say we want to crawl a single page
        result = await crawler.arun(
            url=ECOMMERCE_STATIC,
            config=crawl_config
        )

        if result.success:
            # 5. The extracted content is presumably JSON
            data = json.loads(result.extracted_content)
            print("Extracted items:", data)

            # 6. Show usage stats
            # llm_strategy.show_usage()  # prints token usage
        else:
            print("Error:", result.error_message)

if __name__ == "__main__":
    asyncio.run(main())
