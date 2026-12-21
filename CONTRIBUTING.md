# Contributing to Open Textbooks

Choose a freely readable work that fits the scope of this shelf. Prefer a stable author, publisher or institutional page. Confirm that readers can reach the full text. Flag any regional restrictions. Exclude unauthorized mirrors, sample chapters and referral links.

1. Add one record to `books.json` using an existing topic where possible. Write your own note about a specific reading goal. Identify distinct editions in the title.
2. Run `python build.py` with Python 3.10 or later. Commit the JSON, README and HTML together.
3. Run `python build.py --check`. Open the page locally and test a search. In your pull request explain how to access the book and what it adds.

The weekly `python build.py --links` job tests reachability. A blocked request or timeout calls for manual review. A successful response does not establish access to a complete text.
