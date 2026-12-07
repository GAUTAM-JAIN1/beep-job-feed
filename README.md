# Beep job feed · Backend track

Search 325 fictional job postings by city, title and minimum experience. Requires Python 3.9+.

From the repository root:

    python -m pip install pytest
    pytest -q
    python -m jobfeed.api

Open http://localhost:8000/jobs?city=Pune&q=analyst or set the PORT environment variable before starting.

GET /jobs returns a JSON array sorted by posted_on (newest first). The optional city filter matches a canonical city or alias, and q matches a substring of the title. Both ignore case. By default, listings must accept applicants with zero or one year of experience. Pass fresher_only=false to include experienced roles. An empty result returns 200 and an empty array.

The Python entry point is jobfeed.feed.search(jobs, city=None, role_contains=None, fresher_only=True). Search keeps the newest eligible listing per company, title and canonical city. Equal dates preserve input order.
