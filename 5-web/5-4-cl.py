from playwright.sync_api import Playwright, sync_playwright
import json 
import os

PAGE_CACHE = "/workspace/5-web/cache/"
CL_URL = "https://www.craigslist.org/search/area/syracuse?cat=sse&query={search}#search=2~list~0"
TITLE_SELECTOR = "#search-results-1 > div:nth-child({i}) > div > div > a"
LOCATION_SELECTOR = "#search-results-1 > div:nth-child({i}) > div > div > div > span.result-location"
PRICE_SELECTOR = "#search-results-1 > div:nth-child({i}) > div > div > div > span.priceinfo"

def scrape_craigslist(playwright: Playwright, 
                      search:str,
                      force_refresh:bool=False,
                      limit:int=10) -> list[dict]:
    cache_file = os.path.join(PAGE_CACHE, f"craigslist-{search}.html")    
    browser = playwright.chromium.launch(headless=True)
    # simulate a real browser user agent to avoid being blocked by Craigslist
    user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
    context = browser.new_context(user_agent=user_agent)
    page = context.new_page()

    #use page cache else fallback to actual url
    if not force_refresh and os.path.exists(cache_file):
        print(f"Cache hit for {search}, using cached file: {cache_file}")
        page.goto(f"file://{cache_file}")
    else:
        print(f"Cache miss for {search}, fetching from {CL_URL.format(search=search)}")
        page.goto(CL_URL.format(search=search))
        # wait for the page to load
        page.wait_for_selector("#search-results-1")
        # save page cache
        with open(cache_file, 'w') as f:
            f.write(page.content())
    
    page.wait_for_selector("#search-results-1")
    items = []
    for i in range(2,limit+2):
        link = page.query_selector(TITLE_SELECTOR.format(i=i))
        title = link.inner_text()
        url = link.get_attribute("href")
        location_e = page.query_selector(LOCATION_SELECTOR.format(i=i))
        price_e = page.query_selector(PRICE_SELECTOR.format(i=i))
        location = location_e.inner_text() if location_e else "N/A"
        price = price_e.inner_text() if price_e else "N/A"
        item = {
            "title": title,
            "url": url,
            "location": location,
            "price": price
        }
        items.append(item)

    return items

if __name__ == "__main__":
    import pandas as pd
    import streamlit as st
    st.title("Craigslist Scraper")
    search = st.text_input("Search term", "")
    if search:
        with st.spinner("Scraping Craigslist to get your answers..."):
             with sync_playwright() as playwright:
                items = scrape_craigslist(playwright, search, force_refresh=False, limit=10)
                df = pd.json_normalize(items)
                st.dataframe(df)
    