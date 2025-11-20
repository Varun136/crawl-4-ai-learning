from crawl4ai import AsyncUrlSeeder, SeedingConfig
from config import REAL_PYTHON_URL
import asyncio

seeder = AsyncUrlSeeder()
config = SeedingConfig(
    source="sitemap+cc",
    extract_head=False,
    pattern="*/courses/*",
    max_urls=100 
)

# Get ALL documentation URLs instantly

async def main():
    urls = await seeder.urls(REAL_PYTHON_URL, config)
    

    for url in urls:
        print(url.get("url"))


if __name__ == "__main__":
    asyncio.run(main())