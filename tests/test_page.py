"""通用行为测试：SLA 标签、识别进度、字段计数、渲染快照。"""

from doc_contracts import mock_data, tab_counts
from doc_contracts import JobPoller, UploadSession
from doc_contracts.render import render_tab_bar, render_upload_errors


def test_sla_labels_only_three_values():
    for c in mock_data.CONTRACTS:
        assert c["sla"] in ("正常", "即将超时", "已超时")


def test_progress_only_for_in_progress_contracts():
    for c in mock_data.CONTRACTS:
        if c["tab"] == "核对中":
            assert c["progress"] is not None
            assert 0 <= c["progress"]["percent"] <= 100
            assert c["progress"]["stage"]
        else:
            assert c["progress"] is None


def test_red_fields_never_exceed_total():
    for c in mock_data.CONTRACTS:
        assert 0 <= c["red_fields"] <= c["total_fields"]


def test_contract_ids_unique():
    ids = [c["id"] for c in mock_data.CONTRACTS]
    assert len(ids) == len(set(ids))


def test_upload_session_unknown_file_raises():
    s = UploadSession()
    try:
        s.set_progress("不存在.pdf", 50)
    except KeyError:
        pass
    else:
        raise AssertionError("应报 KeyError")


def test_poller_default_max_is_sixty():
    p = JobPoller("job-x")
    assert p.max_polls == 60


def test_tab_bar_snapshot_is_complete_html():
    html = render_tab_bar()
    assert html.startswith("<!DOCTYPE html>")
    assert html.strip().endswith("</html>")


def test_upload_snapshot_is_complete_html():
    html = render_upload_errors()
    assert html.startswith("<!DOCTYPE html>")
    assert html.strip().endswith("</html>")


def test_counts_sum_equals_contract_total():
    assert sum(tab_counts().values()) == len(mock_data.CONTRACTS)
