import os
from datetime import datetime
from playwright.sync_api import Playwright, sync_playwright, expect
import json
import pandas as pd

CACHE_FOLDER = "/workspace/5-web/cache"
DB_FILE = f"{CACHE_FOLDER}/course_list.json"
COURSE_SELECTOR = "#fssearchresults > article.searchresult.search-courseresult > div > div.cols.noindent > span.text.detail-code.margin--tiny.text--semibold.text--big > strong"
TITLE_SELECTOR = "#fssearchresults > article.searchresult.search-courseresult > div > div.cols.noindent > span.text.detail-title.margin--tiny.text--semibold.text--big > strong"
CREDITS_SELECTOR = "#fssearchresults > article.searchresult.search-courseresult > div > div.cols.noindent > span.text.detail-hours_html.margin--tiny.text--semibold.text--big > strong"
DESCRIPTION_SELECTOR = "#fssearchresults > article.searchresult.search-courseresult > div > div:nth-child(5) > div"

def extract(playwright: Playwright, course: str, override:bool=False) -> str:
    '''
    Extract course from site save page and return filename
    '''
    # cache check
    coursefile = f"{CACHE_FOLDER}/{course.replace(' ', '_')}.html"
    if not override:
        if os.path.exists(coursefile):
            print(f"Cache hit for {course}, returning {coursefile}")
            return coursefile # cache hit, return the filename

    # If no cache hit, proceed with extraction
    print(f"Cache miss for {course}, scraping the course description")
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://coursecatalog.syracuse.edu/")
    page.get_by_role("textbox", name="Search catalog").click()
    page.get_by_role("textbox", name="Search catalog").fill(course)
    page.get_by_role("textbox", name="Search catalog").press("Enter")
    page.wait_for_selector(COURSE_SELECTOR)
    with open(coursefile, 'w') as f:
        f.write(page.content())
    context.close()
    browser.close()

    return coursefile

def transform(course_file: str) -> dict:
    '''
    remove elements from page like title, credits, description and save a dictionary 
    ''' 
    course_file_path = f"file://{course_file}"
    print(f"Transforming course file: {course_file_path}")
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()
    page.goto(course_file_path)
    # Perform transformation logic here
    course = page.query_selector(COURSE_SELECTOR).inner_text()
    title = page.query_selector(TITLE_SELECTOR).inner_text()
    credits = page.query_selector(CREDITS_SELECTOR).inner_text()
    description = page.query_selector(DESCRIPTION_SELECTOR).inner_text()
    course_info = {
        'course': course,
        'title': title,
        'credits': credits,
        'description': description,
        'date': datetime.now().strftime("%Y-%m-%d")
    }
    context.close()
    browser.close()

    return course_info

def load(course:dict, course_list: list[dict], override:bool=False) -> list[dict]:
    '''
    Add course to course list and returns it
    '''
    if not override:
        for existing_course in course_list:
            if existing_course['course'] == course['course']:
                print(f"Course {course['course']} already exists in the list, skipping.")
                return course_list  # Course already exists, return the original list

    # cache miss, we need to add the course to the list
    print(f"Adding course {course['course']} to the list.")
    course_list.append(course)
    return course_list

def read() -> list[dict]:
    '''
    Read course list as json file and return it as list of dictionaries
    '''
    try:
        with open(DB_FILE, 'r') as f:
            course_list = json.load(f)
            return course_list
    except FileNotFoundError:
        return []

def write(course_list: list[dict]) -> None:
    ''' 
    Write course list to json file
    '''
    with open(DB_FILE, 'w') as f:
        json.dump(course_list, f)


if __name__ == "__main__":
    course_list = read()
    with sync_playwright() as playwright:
        courses = ["IST 195", "MAT 221", "MAT 222", "IST 359"]
        for course in courses:
            course_file = extract(playwright, course, override=True)
            course_info = transform(course_file)
            course_list = load(course_info, course_list, override=True)
            write(course_list)

        df = pd.json_normalize(course_list)
        print(df)