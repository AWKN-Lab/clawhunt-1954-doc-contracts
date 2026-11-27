"""AC1：5 个 Tab 各有截图，数量角标与 mock 数据一致。

快照证据：evidence/snapshots/tabs.html（渲染状态快照，见 render.py）。
"""

from doc_contracts import mock_data, tab_counts
from doc_contracts.render import render_tab_bar


def test_five_tabs_present():
    counts = tab_counts()
    assert list(counts.keys()) == ["待核对", "核对中", "已确认", "已驳回", "识别失败"]


def test_badge_counts_match_mock_data():
    counts = tab_counts()
    assert counts == {"待核对": 5, "核对中": 2, "已确认": 2, "已驳回": 1, "识别失败": 2}
    assert sum(counts.values()) == len(mock_data.CONTRACTS) == 12


def test_badge_counts_recomputed_from_contracts():
    expected = {tab: 0 for tab in mock_data.TABS}
    for c in mock_data.CONTRACTS:
        expected[c["tab"]] += 1
    assert tab_counts() == expected


def test_tab_bar_snapshot_contains_all_badges():
    html = render_tab_bar()
    for tab in mock_data.TABS:
        assert tab in html
    assert '<span class="badge">5</span>' in html  # 待核对
    assert '<span class="badge">2</span>' in html  # 核对中 / 已确认 / 识别失败
    assert '<span class="badge">1</span>' in html  # 已驳回


def test_tab_bar_snapshot_counts_match_mock():
    counts = tab_counts()
    html = render_tab_bar(counts)
    for tab, n in counts.items():
        assert f">{tab}<span class=\"badge\">{n}</span>" in html


def test_empty_tab_shows_zero_badge():
    counts = tab_counts([])
    assert counts == {tab: 0 for tab in mock_data.TABS}
    html = render_tab_bar(counts)
    assert html.count('<span class="badge">0</span>') == 5


def test_each_contract_in_exactly_one_tab():
    for c in mock_data.CONTRACTS:
        assert c["tab"] in mock_data.TABS
    tabs = [c["tab"] for c in mock_data.CONTRACTS]
    assert len(tabs) == len(mock_data.CONTRACTS)
