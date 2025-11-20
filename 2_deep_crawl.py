import asyncio
from crawl4ai import AsyncWebCrawler, CrawlerRunConfig
from crawl4ai.deep_crawling import BFSDeepCrawlStrategy, DFSDeepCrawlStrategy
from crawl4ai.content_scraping_strategy import LXMLWebScrapingStrategy

from crawl4ai.deep_crawling import BestFirstCrawlingStrategy
from crawl4ai.deep_crawling.scorers import KeywordRelevanceScorer

from crawl4ai.deep_crawling.filters import FilterChain, URLPatternFilter, DomainFilter

from config import SCRAPING_SITE

# Only crawl the urls that  have 'books' in the url.
url_filter = URLPatternFilter(patterns=["*books*"])
domain_filter = DomainFilter(
        allowed_domains=["quotes.toscrape.com"],
    )

# BFSDeepCrawlStrategy
bfs_strategy = BFSDeepCrawlStrategy(
    max_depth=2, 
    include_external=False,
    max_pages=25,
    filter_chain=FilterChain([url_filter, domain_filter])
)

# DFSDeepCrawlStrategy
# DFS is broken issue: 
# https://github.com/unclecode/crawl4ai/issues/1349
# https://github.com/unclecode/crawl4ai/issues/1510
dfs_strategy = DFSDeepCrawlStrategy(
    max_depth=2, 
    include_external=True,
    max_pages=25
)

# BestFirstCrawlingStrategy.
scorer = KeywordRelevanceScorer(
    keywords=["quotes", "to_scrap"],
    weight=0.7
)
best_strategy = BestFirstCrawlingStrategy(
    max_depth=2,
    include_external=False,
    url_scorer=scorer,
    max_pages=25,
)

# Config
config = CrawlerRunConfig(
    deep_crawl_strategy=bfs_strategy,
    scraping_strategy=LXMLWebScrapingStrategy(),
    verbose=True
)


async def main():

    async with AsyncWebCrawler() as crawler:
        results = await crawler.arun(SCRAPING_SITE, config=config)

        print(f"Crawled {len(results)} pages in total")
        print(results[0].links)

        # Access individual results
        for result in results[:3]:  # Show first 3 results
            print(f"URL: {result.url}")
            print(f"Depth: {result.metadata.get('depth', 0)}")

if __name__ == "__main__":
    asyncio.run(main())