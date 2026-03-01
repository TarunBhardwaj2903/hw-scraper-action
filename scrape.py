import asyncio
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup
import re

async def scrape_tables():
    seeds = [67, 68, 69, 70, 71, 72, 73, 74, 75, 76]
    base_url = "https://sanand0.github.io/tdsdata/js_table/?seed="
    total_sum = 0
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        
        for seed in seeds:
            url = f"{base_url}{seed}"
            print(f"Scraping: {url}")
            await page.goto(url)
            
            # Wait for table to be loaded. It's rendered via JS.
            try:
                await page.wait_for_selector('table', timeout=10000)
            except Exception as e:
                print(f"Table not found on {url}")
                continue
                
            content = await page.content()
            soup = BeautifulSoup(content, 'html.parser')
            tables = soup.find_all('table')
            
            for table in tables:
                tds = table.find_all(['td', 'th'])
                for td in tds:
                    num_match = re.search(r'-?\d+', td.get_text())
                    if num_match:
                        try:
                            # Actually, we should just extract numbers and add them,
                            # the task says "compute the sum of all numbers in all tables".
                            text = td.get_text().strip()
                            # It is possible a cell contains something like '10', ' 20 ', etc.
                            if text.lstrip('-').isdigit():
                                total_sum += int(text)
                        except Exception:
                            pass
                            
        await browser.close()
        
    print(f"TOTAL SUM OF ALL NUMBERS: {total_sum}")

if __name__ == "__main__":
    asyncio.run(scrape_tables())
