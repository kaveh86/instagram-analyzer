# Instagram Analyzer

An AI agent that reads an Instagram account's stats, explains why some posts do better than others and what holds the page back, and gives tips to grow.

## Progress

- [x] Phase 0: Plan and setup (requirements, user stories, project board, repo)
- [x] Phase 1: Meta access (developer app, token, first API request)
- [x] Phase 2: Collector and SQLite database
- [x] Phase 3: Basic analysis and tests
- [ ] Phase 4: AI agent for explanations and tips
- [ ] Phase 5: Command line tool and Streamlit web page
- [ ] Phase 6: Testing with a real creator
- [ ] Phase 7: Scheduling and posting (optional)
- [ ] Phase 8: Final cleanup

## Tech

Python, Instagram Graph API, SQLite

## Setup

1. Clone the repo and create a virtual environment.
2. Install the libraries: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and fill in your own values.
4. Test your token: `python scripts/check_token.py`
5. Collect your posts and insights: `python scripts/collect.py`
6. Print the analysis report: `python scripts/analyze.py`
7. Run the tests: `pytest`

Note: the Instagram API returns a few posts fewer than the app's post count, and some posts have no insights.
