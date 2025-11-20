import asyncio
from crawl4ai import AsyncWebCrawler
from crawl4ai.async_configs import BrowserConfig, CrawlerRunConfig, CacheMode
from crawl4ai import JsonCssExtractionStrategy, JsonXPathExtractionStrategy

from config import ECOMMERCE_STATIC
import json


css_schema = {
        "name": "Scraping Site",
        "baseSelector": "div.card.thumbnail",    # Repeated elements
        "fields": [
            {
                "name": "heading",
                "selector": "a.title",
                "type": "text"
            },
            {
                "name": "description",
                "selector": "p.description",
                "type": "text"
            }
        ]
}
css_extraction_strategy = JsonCssExtractionStrategy(css_schema, verbose=True)

xpath_schema = {
        "name": "Scraping Site",
        "baseSelector": "//div[@class='card thumbnail']",
        "fields": [
            {
                "name": "heading",
                "selector": ".//a[@class='title']",
                "type": "text"
            },
            {
                "name": "description",
                "selector": ".//p[@class='description card-text']",
                "type": "text"
            }
        ]
}
xpath_extraction_strategy = JsonXPathExtractionStrategy(xpath_schema, verbose=True)


async def main():
    browser_config = BrowserConfig()  # Default browser configuration
    run_config = CrawlerRunConfig(extraction_strategy=xpath_extraction_strategy)   # Default crawl run configuration

    async with AsyncWebCrawler(config=browser_config) as crawler:
        result = await crawler.arun(
            url=ECOMMERCE_STATIC,
            config=run_config
        )
        if not result.success:
            print("Crawl failed:", result.error_message)
            return

        # 5. Parse the extracted JSON
        data = json.loads(result.extracted_content)
        print(f"Extracted {len(data)} coin entries")
        print(json.dumps(data, indent=2) if data else "No data found")

if __name__ == "__main__":
    asyncio.run(main())
