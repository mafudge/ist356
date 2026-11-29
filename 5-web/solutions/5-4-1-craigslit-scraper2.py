from playwright.sync_api import Playwright, sync_playwright
import json 
import os

PAGE_CACHE = "/workspace/5-web/cache/"

def scrape_craigslist(playwright: Playwright, search:str) -> list[dict]:
    cache_file = os.path.join(PAGE_CACHE, f"craigslist-{search}.html")    
    browser = playwright.chromium.launch(headless=True)
    # simulate a real browser user agent to avoid being blocked by Craigslist
    user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
    context = browser.new_context(user_agent=user_agent)
    page = context.new_page()

    #use page cache else fallback to actual url
    if os.path.exists(cache_file):
        print(f"Cache hit for {search}, using cached file: {cache_file}")
        page.goto(f"file://{cache_file}")
    else:
        print(f"Cache miss for {search}, scraping the Craigslist page")
        url = f"https://www.craigslist.org/search/area/syracuse?cat=sss&query={search}#search=2~list~0"
        page.goto(url)
        page.wait_for_selector("#search-results-1")
        # save to cache
        print(f"Saving page content to cache: {cache_file}")
        with open(cache_file, 'w') as f:
            f.write(page.content())

    for i in range(2,5):
        link = page.query_selector(f"#search-results-1 > div:nth-child({i}) > div > div > a")
        location = page.query_selector(f"//html//body//div[1]//main//div[1]//div[4]//div[2]//div[3]//div[{i}]//div//div//div//span[2]")
        price = page.query_selector(f"#search-results-1 > div:nth-child({i}) > div > div > div > span.priceinfo")

        print(i, link.get_attribute("href"))
        print(" ",link.inner_text())
        print(" ",location.inner_text() if location else "N/A")
        print(" ",price.inner_text())

    print("OK")
    


if __name__ == "__main__":
    with sync_playwright() as playwright:
        scrape_craigslist(playwright, "tires")
        
