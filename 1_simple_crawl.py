import asyncio
from crawl4ai import AsyncWebCrawler, CrawlResult
from crawl4ai.async_configs import BrowserConfig, CrawlerRunConfig, CacheMode

from config import SCRAPING_SITE


run_config_1 = CrawlerRunConfig(
        word_count_threshold=10, # Minimum words per content block
        excluded_tags=['form', 'header'],
        exclude_external_links=True,
        remove_overlay_elements=True, # Remove popups/modals
        cache_mode=CacheMode.ENABLED  # Use cache if available
    )


async def main():
    browser_config = BrowserConfig()  # Default browser configuration
    run_config = CrawlerRunConfig()   # Default crawl run configuration

    async with AsyncWebCrawler(config=browser_config) as crawler:
        result: CrawlResult = await crawler.arun(
            url=SCRAPING_SITE,
            config=run_config_1
        )
        # print(result.html)         # Raw HTML
        # print(result.cleaned_html) # Cleaned HTML
        print(result.markdown.raw_markdown) # Raw markdown from cleaned html
        # print(result.markdown.fit_markdown)

if __name__ == "__main__":
    asyncio.run(main())


"""
Notes:
    1. Browser configuration (browser config) refers to the settings or parameters used to control 
        how a browser behaves when accessing websites.
        eg: headers, cookies, user-agent, JavaScript support, proxies, and timeouts.
"""