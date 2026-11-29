import re
from playwright.sync_api import Playwright, sync_playwright, expect
from time import sleep
import streamlit as st

def scrape_course_info(playwright: Playwright, course_code: str) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://coursecatalog.syracuse.edu/")
    page.get_by_role("textbox", name="Search catalog").click()
    page.get_by_role("textbox", name="Search catalog").fill(course_code)
    page.get_by_role("textbox", name="Search catalog").press("Enter")
    sleep(1)
    # extract course code
    course_element =page.query_selector("span > strong")
    course_text = course_element.inner_text()
    #extract course description
    
    course_desc_element = page.query_selector("#fssearchresults > article.searchresult.search-courseresult > div > div:nth-child(5) > div")
    course_desc_text = course_desc_element.inner_text()

    # ---------------------
    context.close()
    browser.close()

    result = { 'course' : course_text, 'description' : course_desc_text }
    return result

# main
st.title("Course Catalog")
course = st.text_input("Enter a course code (e.g., IST 414):")
if course:
    with st.spinner("Searching for course information..."):
        -m 