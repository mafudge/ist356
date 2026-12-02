# IST356: Programming Techniques for Data Analytics

```
  🗓️ Term: Fall 2026 

  🏛️ Room: Hinds Hall 111

  📋Sections:

  IST 356 M001 (15927):  Tu/Th  9:30a - 10:50a
  IST 356 M002 (15956):  Tu/Th  2:00p - 3:20p


  👨 Professor: Michael Fudge
  ✉️ Email: mafudge@syr.edu
  🕰️ Office Hours: Tues/Thur: 11:00am - 12:30pm Hinds 314

```

## Course Description
Approaches for building pipelines in data analytics using the Python programming language; data cleaning, extraction, wrangling, API’s, web scraping. Building data products. Programming experience required.

### Additional Course Description

This course is a tour of programming techniques for building data pipelines for analytics. It will not just emphasize exploratory approaches, but also techniques to build extract transform load pipelines to run code in production. 
Throughout the course we will learn how to source data from a variety of sources (files, data streams, APIs, web scraping, etc.) and ultimately transform data as to prepare it for dashboards or machine learning. You will also learn 
some simple data visualization but that is not the primary emphasis of the course. 

### Prerequisites

 This courses uses the Python programming language. Proficiency n any programming language is the only pre-requisite. Students should have a clear understanding of these concepts: 

 - Input, output, variables and data types
 - Control flow statements (if, for, while)
 - Functions (function definition, calling, parameters, return values)
 - Data structures (lists, dictionaries)
 - Using code in other libraries 

### Audience: IST256 or IST356?

This course is intended as a follow up course to IST256. It is also appropriate for students with prior experience with programming who have an interest in data analytics.

- IST256 is for students with little to no programming experience. The course content is 75% python fundamentals and 25% python for data analytics. 
- IST356 is for students with prior programming experience. The course content is 25% python fundamentals and 75% python for data analytics. 

Are you ready for this course? 🧪 <a href="diagnostic/index.html">Take the diagnostic assessment.</a>

### Credits

3 credits

### Course Fees

None

## Learning Objectives

Upon completion of this course, students will be able to:

1. Explain techniques for sourcing or transforming data, and be able to justify the choice of technique
2. Solve data-oriented problems using programming techniques
3. Evaluate different code modules and application programming interfaces for suitability
4. Apply data transformational programming techniques to build a larger data pipelines
5. Create production quality data pipelines from exploratory code


## Textbooks And Supplies

### 📖 Textbooks

There is no textbook you need to purchase for this course. All required readings are available freely online, and in many cases, the online sources are the most up-to-date references to the relevant course material. See reading list section for additional details. 

#### Main Text

- Python Programming for Data Science, by T. Beuzen (2021)
[https://www.tomasbeuzen.com/python-programming-for-data-science/](https://www.tomasbeuzen.com/python-programming-for-data-science/)


### Bring Your Own Device

You are expected to bring your computer to each class session. This class is very hands-on, and you will be programming in class often using your own device.

#### Software to install and Github

This course requires you to install software on your computer, or use a cloud computer from your Github account. Instructions are provided here:

🧑‍🏫 [IST356 Course Setup](0-intro/0-0-setup.md)

> **Please complete the course setup ASAP. The expectation is you will be ready to code on the first day of class.**

## Course Requirements and Expectations

### Attendance and Participation

You are expected to attend and participate in every class session. If you must miss class, you are responsible for making up the work and catching up on what you missed. Do not expect a pre-recorded lecture or instructor support if you miss class. A suggestion is to partner with a classmate to share notes from class.

### Assignments

The assignments are programming / problem solving activities that you will complete outside of class. The assignment due dates are posted on the course schedule. Consider these assignments formative assessments - practice so you can get better at computational thinking, problem solving and writing code. It is important to reflect upon your work and take an honest assessment of your abilities as you complete each assignment. 

Each Monday we will review the homework assignment. Students will be asked to contribute to the discussion.

Factors affecting your grade:

- Is the code working and correct?
- Were the instructions followed? (e.g. commit after each function is written)
- Good reflection: specific, uses terminology, actionable
- Handed in on time, so your prof only needs to review submissions 1 time.

### Exams

Exams are summative assessments. They are designed to test your knowledge of the material.  The exams will be issued in class on the dates posted on the course schedule. Exams are closed-book but you may bring one 8.5x11 sheet of paper with your notes on it. Exams length is 60 minutes. They will be a mix of mix of multiple choice, short answer and code tracing and code writing.

### Project
 
The project is your opportunity to demonstrate what you have learned in an experiential fashion. You will build a data pipeline of your own choosing — your data, your question, your design. There is no required topic or tech stack beyond the minimum requirements below; creativity is encouraged.
 
Because AI tools are permitted in this course, **the project is graded on what you can show you understand, not only on what you built.** That is why the submission includes two short videos alongside your code. A polished pipeline you cannot explain will earn less than a simpler one you understand thoroughly.
 
#### Minimum Requirements
 
Your pipeline should:
 
- Acquire data with code from at least one source (files, a web API, web scraping, etc.).
- Transform the data using techniques from the course (e.g. cleaning, merging, reshaping, string/date handling).
- Save its output in a format suitable for downstream use.
- Feed a simple visualization or dashboard that shows the output is useful.
- Show how you got there. Your code base should be more than the end product: the steps along the way (early attempts, experiments, intermediate versions) should be saved, either in folders or in your git commit history. The final version should be production-quality (e.g. organized into functions/modules, with error handling, tests where sensible, and secrets kept out of code).
The more course techniques you use *appropriately and can explain*, the higher your grade. Choosing a technique because it fits the problem matters more than using as many as possible.
 
#### What to Turn In
 
Submit the following in the Blackboard project dropbox by the due date (see the Class Schedule / registrar final exam schedule):
 
1. **GitHub repository link** containing:
   - Your final code, plus the work that led to it (in folders and/or commit history)
   - A `README.md` with: a one-paragraph description of the project, how to install and run it, the data sources used, and an **AI use statement** (which tools you used and what you used them for, per the course AI policy)
2. **Video 1 — Overview & Demo** (**3 minutes, hard limit**). Screen recording with narration.
3. **Video 2 — Reflection** (**7 minutes, hard limit**). You must be **on camera** (picture-in-picture with your screen is ideal).
Post videos as links I can open without requesting access (e.g. unlisted YouTube, Panopto, or a OneDrive/Google Drive link shared with view access).
 
> **Video time limits are hard limits.** I stop each video at the time limit (3:00 for Video 1, 7:00 for Video 2). Your grade is based only on what is presented before that mark; anything after it is not watched and earns no credit. Plan and rehearse so you cover every required item within the time.
 
#### Video 1 — Overview & Demo (3 min hard limit)
 
The purpose of this video is to make sure I evaluate your project the way you intended it. Cover:
 
- **The problem:** what question does your pipeline answer, and for whom?
- **The data:** where it comes from and how you get it.
- **The demo:** run the pipeline end to end, then show the output and the visualization/dashboard, and explain what it tells us.
If part of your pipeline takes a while to run (e.g. scraping or slow API calls), you may cut or speed up the waiting time in your video. Do not fake or stage the output.
 
#### Video 2 — Reflection (7 min hard limit, on camera)
 
The purpose of this video is for you to demonstrate what *you* learned. Speak in your own words; using notes or talking points is fine, but do not read a script. Address each of the following:
 
1. **Approach.** How did you go about building this? Why these data sources and techniques? What did you try that did not work?
2. **Code walkthrough.** Show your code on screen and walk through **at least three** meaningful parts. For each, explain what it does, why you did it that way, and which course concept it reflects (for example: `merge` vs. `concat`, `melt`/`pivot`, `apply` with lambdas, API requests with error handling or caching, Playwright locators, Streamlit state/caching, FastAPI endpoints, Plotly/Folium visualizations).
3. **How the code evolved.** Using your commit history or saved folders, show how the code changed from early attempts to the final version. What did you change along the way, and why do those changes make the final code more production-ready?
4. **AI use.** What did you use AI for? Describe at least one time the AI's output was wrong, incomplete, or needed changing, and how you found and fixed it.
5. **Gap analysis.** What are the weaknesses of your final product (data quality, edge cases, error handling, testing, scalability, usability)? What would you improve next, and in what order?
I may ask to meet briefly with you to walk through your code if anything in your submission needs clarification.
 
#### Project Rubric (20 points)
 
**Part A — The Pipeline (8 pts)**
 
| Criterion | Pts | Full credit | Partial credit | No credit |
| --------- | --- | ----------- | -------------- | --------- |
| A1. Runs and is reproducible | 2 | Runs end to end from the README instructions without fixes; README is complete, including the AI use statement (2) | Runs with minor fixes or missing steps; README incomplete (1) | Does not run, or no README (0) |
| A2. Course techniques, appropriately applied | 3 | Several techniques from different units, each a good fit for the problem **and explained in the reflection** (3) | A few techniques, or some are a poor fit or not explained (1–2) | Little evidence of course techniques (0) |
| A3. Development history and production quality | 2 | Folders or commit history clearly show the steps toward the final product; final code is organized into functions/modules with error handling and sensible structure (2) | Little evidence of the work along the way, or the final code is not production-quality (1) | Only the end product, with no development history and no production structure (0) |
| A4. Output and visualization | 1 | Visualization or dashboard built from pipeline output demonstrates its usefulness (1) | — | Missing or not connected to pipeline output (0) |
 
**Part B — Video 1: Overview & Demo (3 pts)**
 
| Criterion | Pts | Full credit | Partial credit | No credit |
| --------- | --- | ----------- | -------------- | --------- |
| B1. Intent | 1 | Problem, audience, and data sources are clearly stated (1) | — | Unclear or missing (0) |
| B2. Live demo | 2 | Pipeline runs end to end on video; output and visualization are shown and interpreted (2) | Partial run, or output shown without interpretation (1) | No demo (0) |
 
**Part C — Video 2: Reflection (9 pts)**
 
| Criterion | Pts | Full credit | Partial credit | No credit |
| --------- | --- | ----------- | -------------- | --------- |
| C1. Approach and AI use | 2 | Explains and justifies choices, including dead ends; candidly describes AI use with a specific example of correcting or adapting AI output (2) | Describes what was done with little justification, or AI use is vague (1) | Missing (0) |
| C2. Code walkthrough and course connections | 4 | Walks through 3+ meaningful parts of the code on screen, in own words, using correct course terminology; clearly explains *why*, not just *what*; explains how the code evolved (4) | Explanations are mostly *what* rather than *why*, use little course terminology, or cover fewer than 3 parts (2–3) | Superficial, read from a script, or unable to explain own code (0–1) |
| C3. Gap analysis | 2 | Identifies specific, honest weaknesses and a prioritized plan for improvement (2) | Weaknesses are generic ("add more features") or improvements are not tied to them (1) | Missing (0) |
| C4. On camera, own words | — | Required. Reflections not on camera, or not in the student's own words, will receive no credit for Part C. | | |
 
**Time limits apply to Parts B and C:** only content presented before 3:00 (Video 1) and 7:00 (Video 2) is graded.
 
**How the parts work together:** A technique only earns credit in A2 if you demonstrate understanding of it in your reflection. Code you cannot explain counts as code you did not write.
 
## Grading

| Assessment | Type | Learning Outcomes | Quantity | Points Each | Points Total |
|------------|------|-------------------|----------|-------------|--------------|
| Assignments | Formative | 1, 2 | 8 | 10 | 80 |
| Exams | Summative | 3, 4 | 2 | 50 | 100 |
| Project | Summative | 5 | 1 | 20 | 20 |
| **Total** | | | | | **200** |

### Grading Table

The following grading scale translates your total points earned into a letter grade to be submitted to the University registrar.

| Student Achievement | Total Points Earned	| Registrar Grade |Grade Points |
|---------------------|---------------------|-----------------|-------------|
| Mastery | 190 - 200 | A | 4.000 |
| | 180 - 189 | A- | 3.666 |
| Satisfactory | 170 - 179 | B+ | 3.333 |
| | 160 - 169   | B | 3.000 |
| | 150 - 159  | B- | 2.666 |
| Low Passing  | 140 - 149 | C+ | 2.333 |
| | 130 - 139  | C | 2.000 |
| | 120 - 129  | C- | 1.666 |
| Unsatisfactory | 100 - 119  | D | 1.000 |
| | 0 - 99 | F | 0.000 |

## Other Policies

### Use of AI in this Course

Based on the assignments in this course and our specified learning outcomes, the full use of artificial intelligence (AI) as a tool, with disclosure and citation, is permitted in this course. Students do not need to ask permission to use these tools before starting an assignment, but they must explicitly and fully indicate which tools were used and describe how they were used. Exams are issued in class with the understanding that AI will not be permitted.

## Class Schedule

| Week | Tuesday Class | Thursday Class | Friday Assignment Due |
|-----|-----|-----|-----|
| 1 | 8/25 | 8/27 | 8/28 |
|   | Course Introduction | Python 1-1 |  |
| 2 | 9/1 | 9/3 | 9/4 |
|   | Python 1-2 | Python 1-3 | Assignment 1 (A1) — Submission Practice |
| 3 | 9/8 | 9/10 | 9/11 |
|   | Python 1-4 | UI 2-1 |  |
| 4 | 9/15 | 9/17 | 9/18 |
|   | UI 2-2 | Data Wrangling 3-1 | Assignment 2 (A2) — Python |
| 5 | 9/22 | 9/24 | 9/25 |
|   | Data Wrangling 3-2 | Data Wrangling 3-3 | Assignment 3 (A3) — UI/Streamlit |
| 6 | 9/29 | 10/1 | 10/2 |
|   | Data Wrangling 3-4 | Data Wrangling 3-5 |  |
| 7 | 10/6 | 10/8 | 10/9 |
|   | Data Wrangling 3-6 | Exam 1 Review | Assignment 4 (A4) — Data Wrangling 1 |
| 8 | 10/13 | 10/15 | 10/16 |
|   | No Class: Fall Break | Exam 1 (E1) — 50 pts |  |
| 9 | 10/20 | 10/22 | 10/23 |
|   | Web APIs 4-1 | Web APIs 4-2 | Assignment 5 (A5) — Data Wrangling 2 |
| 10 | 10/27 | 10/29 | 10/30 |
|   | Web APIs 4-3 | Web APIs 4-4 |  |
| 11 | 11/3 | 11/5 | 11/6 |
|    | Web Scraping 5-1 | Web Scraping 5-2 | Assignment 6 (A6) — Web APIs |
| 12 | 11/10 | 11/12 | 11/13 |
|   | Web Scraping 5-3 | Web Scraping 5-4 |  |
| 13 | 11/17 | 11/19 | 11/20 |
|   | Data Visualization 6-1 | Data Visualization 6-2 | Assignment 7 (A7) — Web Scraping |
| 14 | 11/24 | 11/26 |  |
|   | No Class: Thanksgiving | No Class: Thanksgiving |  |
| 15 | 12/1 | 12/3 | 12/4 |
|   | Data Visualization 6-3 | Data Visualization 6-4 |  |
| 16 | 12/8 | 12/10 | 12/11 |
|   | Exam 2 (E2) — 50 pts, Last Day of Classes | No Class: Final Exam Period | Assignment 8 (A8) — Data Visualization |
| Finals | 12/10 - 12/15 |  |  |
|   | Project Due (P) — see registrar final exam schedule |  |  |


## Reading List

### Unit 1. Python Essentials (Python)

#### Reading List

- Python 1-1: Input, output, variables, types, conditionals 
    - [https://www.tomasbeuzen.com/python-programming-for-data-science/](https://www.tomasbeuzen.com/python-programming-for-data-science/)  (1.1 to 1.7) 
- Python 1-2: Iterations, lists, dictionaries, comprehensions
    - [https://www.tomasbeuzen.com/python-programming-for-data-science/](https://www.tomasbeuzen.com/python-programming-for-data-science/) (2.1 to 2.4)
- Python 1-3: Functions, documentaion, strings, files
    - [https://www.tomasbeuzen.com/python-programming-for-data-science/](https://www.tomasbeuzen.com/python-programming-for-data-science/) (2.5 to 2.10)
    - For files / context Managers: [https://realpython.com/python-with-statement](https://realpython.com/python-with-statement)    
- Python 1-4: Modules, import, pip, testing
    - [https://www.tomasbeuzen.com/python-programming-for-data-science/](https://www.tomasbeuzen.com/python-programming-for-data-science/)  (3.1 to 3.2, and 4.1 to 4.4)

#### Reference Documenation

- Official Python Docs: [https://docs.python.org/3/](https://docs.python.org/3/)
- PY4E - Python for Everybody. (2018). Py4e.com. [https://www.py4e.com/book](https://www.py4e.com/book)

### Unit 2. User Interface (UI)

#### Reading List

- UI 2-1: Ipywidgets and Interact in Jupyter
  - [https://ipywidgets.readthedocs.io/en/latest/examples/Using%20Interact.html#using-interact](https://ipywidgets.readthedocs.io/en/latest/examples/Using%20Interact.html#using-interact) 
- UI 2-2: Streamlit interactions
  - [https://docs.streamlit.io/get-started/fundamentals/main-concepts](https://docs.streamlit.io/get-started/fundamentals/main-concepts) 

#### Reference Documenation

- IPywidget list: [https://ipywidgets.readthedocs.io/en/latest/examples/Widget%20List.html](https://ipywidgets.readthedocs.io/en/latest/examples/Widget%20List.html) 
- Streamlit API Reference: [https://docs.streamlit.io/develop/api-reference](https://docs.streamlit.io/develop/api-reference)

### Unit 3. Data Wrangling

#### Reading List

- Data 3-1: Pandas: series, data frame, index, numpy types, Nan, slicing
  - [https://www.tomasbeuzen.com/python-programming-for-data-science/](https://www.tomasbeuzen.com/python-programming-for-data-science/) (7.1 - 7.4) 
- Data 3-2: Loading / saving, file formats json, csv, parquet, pickle, HTML
  - [https://www.tomasbeuzen.com/python-programming-for-data-science/](https://www.tomasbeuzen.com/python-programming-for-data-science/) (8.1 - 8.2) 
- Data 3-3: Working with multiple dataframes: Concat, Merge
  - [https://www.tomasbeuzen.com/python-programming-for-data-science/](https://www.tomasbeuzen.com/python-programming-for-data-science/) (8.4)
- Data 3-4: Apply, iterations, lambdas
  - [https://www.tomasbeuzen.com/python-programming-for-data-science/](https://www.tomasbeuzen.com/python-programming-for-data-science/) (8.3)
- Data 3-5: Reshaping: Group by / aggregations, Pivot, Melt
  - [https://www.tomasbeuzen.com/python-programming-for-data-science/](https://www.tomasbeuzen.com/python-programming-for-data-science/) (8.5)
- Data 3-6: String and Date Handling
  - [https://www.tomasbeuzen.com/python-programming-for-data-science/](https://www.tomasbeuzen.com/python-programming-for-data-science/) (9.1, 9.2, 9.5)

#### Reference Documentation

- Pandas 2 documentation. [https://pandas.pydata.org/docs/reference/index.html](https://pandas.pydata.org/docs/reference/index.html)

### Unit 4. Web APIs

#### Reading List

- API 4-1: HTTP basics, requests, caching, error handling
  - Python Requests Quickstart: [https://requests.readthedocs.io/en/latest/user/quickstart/](https://requests.readthedocs.io/en/latest/user/quickstart/)
- API 4-2: Reading swagger, GET/POST, API Keys 
  - Fudge, M. (2018) Web APIs In Python. [https://ist256.com/readings/Web-APIs-In-Python.html](https://ist256.com/readings/Web-APIs-In-Python.html) (Parts 1-3)
- API 4-3: Open AI, AWS, Azure, Google APIs, OAUTH2 Flows
  - [https://ist256.com/readings/Web-APIs-In-Python.html](https://ist256.com/readings/Web-APIs-In-Python.html) (Part 4)
- API 4-4: Hosting your own API with FastAPI
  - Fast API Tutorial. [https://fastapi.tiangolo.com/tutorial/](https://fastapi.tiangolo.com/tutorial/) 

#### Reference Documentation

- Python Requests API Reference: [https://requests.readthedocs.io/en/latest/api/](https://requests.readthedocs.io/en/latest/api/) 
- The iSchool IoT Portal: [https://portal.ischool-iot.net](https://portal.ischool-iot.net)
- OpenAPI Specification - Version 3.0.3  Swagger. (2020). [https://swagger.io/specification](https://swagger.io/specification)
- RFC6749. The OAuth 2.0 Authorization Framework (2012) [https://datatracker.ietf.org/doc/html/rfc6749](https://datatracker.ietf.org/doc/html/rfc6749)
‌- FastAPI Reference. [https://fastapi.tiangolo.com/reference/](https://fastapi.tiangolo.com/reference/) 


### Unit 5. Web Scraping 

#### Reading List

- Web 5-1: HTML basics, scraping techniques
  - Web Scraping with Python Playwright. [https://scrapfly.io/blog/web-scraping-with-playwright-and-python/](https://scrapfly.io/blog/web-scraping-with-playwright-and-python/)
- Web 5-2: Playwright locators: finding data on the page
  - Playright documentaiton: locators. [https://playwright.dev/python/docs/locators](https://playwright.dev/python/docs/locators)
- Web 5-3: Playwright inputs: actionability
  - [https://playwright.dev/python/docs/actionability](https://playwright.dev/python/docs/actionability)
- Web 5-4: Playwright: authentication
  - [https://playwright.dev/python/docs/auth](https://playwright.dev/python/docs/auth)
   
#### Reference Documentation 

- Python Playwright docs: [https://playwright.dev/python/](https://playwright.dev/python/)
- CSS Selectors Cheat Sheet: [https://www.freecodecamp.org/news/css-selectors-cheat-sheet/](https://www.freecodecamp.org/news/css-selectors-cheat-sheet/)


### Unit 6. Data Visualization

#### Reading List

- Viz 6-1: Plotting basics, matplotlib /seaborn 
  - [https://www.tomasbeuzen.com/python-programming-for-data-science/](https://www.tomasbeuzen.com/python-programming-for-data-science/) (9.4)
  - Fudge, M. (2024) Python Visualizations. [https://github.com/ist256/fall2024/blob/main/lessons/12-Visualization/DataVisualization.ipynb](https://github.com/ist256/fall2024/blob/main/lessons/12-Visualization/DataVisualization.ipynb) (1-6 Seaborn)
- Viz 6-2: Folium / Leaflet
  - Fudge, M. (2024) Python Visualizations. [https://github.com/ist256/fall2024/blob/main/lessons/12-Visualization/DataVisualization.ipynb](https://github.com/ist256/fall2024/blob/main/lessons/12-Visualization/DataVisualization.ipynb) (8-9 Folium)
- Viz 6-3: Plotly
  - [https://plotly.com/python/plotly-fundamentals/](https://plotly.com/python/plotly-fundamentals/) (The first 4 tutorials - Figures to Plotly express)
- Viz 6-4: Choropleths / GeoPandas
  - Introduction to Geopandas: [https://geopandas.org/en/stable/getting_started/introduction.html](https://geopandas.org/en/stable/getting_started/introduction.html)

#### Reference Documentation 


- Plotly for Python: [https://plotly.com/python/plotly-fundamentals/](https://plotly.com/python/plotly-fundamentals/)
- API reference — Seaborn Documentation. [https://seaborn.pydata.org/api.html](https://seaborn.pydata.org/api.html)
- Folium documentation. [https://python-visualization.github.io/folium/quickstart.html](https://python-visualization.github.io/folium/quickstart.html)
- Seaborn Documentation. [https://seaborn.pydata.org/api.html](https://seaborn.pydata.org/api.html) 
- Geopandas Documentation. [https://geopandas.org/](https://geopandas.org/)