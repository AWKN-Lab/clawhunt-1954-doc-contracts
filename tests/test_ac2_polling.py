"""AC2：轮询 60 次后停止请求并出现刷新提示（使用假定时器的组件测试）。

本样品用假定时器 JobPoller.tick() 驱动轮询：每 tick 一轮；
真实页面用 setInterval + Vitest 假定时器，同一语义。
"""

from doc_contracts import MAX_POLLS, POLL_INTERVAL_SECONDS, JobPoller


def test_poll_interval_is_five_seconds():
    assert POLL_INTERVAL_SECONDS == 5


def test_max_polls_is_sixty():
    assert MAX_POLLS == 60


def test_polling_stops_after_sixty_ticks():
    p = JobPoller("job-001")
    for _ in range(60):
        assert p.tick() is True
    assert p.poll_count == 60
    assert p.stopped is True
    assert p.refresh_prompt is True


def test_no_request_after_stop():
    p = JobPoller("job-001")
    for _ in range(60):
        p.tick()
    requests_before = len(p.requests)
    assert p.tick() is False
    assert p.tick() is False
    assert len(p.requests) == requests_before == 60


def test_no_refresh_prompt_before_sixty():
    p = JobPoller("job-001")
    for _ in range(59):
        p.tick()
    assert p.stopped is False
    assert p.refresh_prompt is False
    assert p.poll_count == 59


def test_each_tick_issues_one_request():
    p = JobPoller("job-001")
    for _ in range(10):
        p.tick()
    assert p.requests == ["GET /api/doc/contracts/job-001/job"] * 10


def test_complete_before_limit_stops_without_prompt():
    p = JobPoller("job-001")
    for _ in range(20):
        p.tick()
    p.complete()
    assert p.stopped is True
    assert p.refresh_prompt is False
    assert p.tick() is False
    assert len(p.requests) == 20


def test_status_reports_counts():
    p = JobPoller("job-002")
    for _ in range(60):
        p.tick()
    s = p.status()
    assert s == {"job_id": "job-002", "poll_count": 60, "stopped": True,
                 "refresh_prompt": True, "requests": 60}
