from jobfeed.feed import search


def test_search_combines_filters_and_keeps_newest_eligible_duplicate():
    base = dict(company="Acme", title="Data Analyst", city="Bangalore", experience="1-3 years")
    jobs = [
        dict(base, posted_on="2026-11-01"),
        dict(base, posted_on="2026-11-03", city="BENGALURU"),
        dict(base, posted_on="2026-11-04", experience="5+ years"),
        dict(base, posted_on="2026-11-02", company="Orbit"),
        dict(base, posted_on="2026-11-05", city="Pune"),
        dict(base, posted_on="2026-11-06", title="Engineer"),
    ]
    matches = search(jobs, " bangalore ", "ANALYST")
    assert [job["posted_on"] for job in matches] == ["2026-11-03", "2026-11-02"]
    assert all(job["city"] == "Bengaluru" for job in matches)
    assert search(jobs, "Bengaluru", "analyst", False)[0]["posted_on"] == "2026-11-04"
    assert search(jobs, "Mumbai") == []
    assert jobs[1]["city"] == "BENGALURU"
