"""AC4：无分派权限的 mock 用户看不到分派按钮（组件测试断言）。

mock 用户：有权限的审核员（contract:assign）与无权限的普通用户。
"""

from doc_contracts import can_assign, visible_row_actions
from doc_contracts import mock_data

ADMIN = {"name": "赵六", "permissions": ["contract:assign", "contract:review"]}
PLAIN = {"name": "张三", "permissions": ["contract:review"]}
NOBODY = {"name": "访客", "permissions": []}


def _contract(tab):
    return next(c for c in mock_data.CONTRACTS if c["tab"] == tab)


def test_admin_can_assign():
    assert can_assign(ADMIN) is True


def test_plain_user_cannot_assign():
    assert can_assign(PLAIN) is False


def test_user_without_permissions_cannot_assign():
    assert can_assign(NOBODY) is False
    assert can_assign(None) is False
    assert can_assign({}) is False


def test_no_assign_button_for_plain_user():
    actions = visible_row_actions(PLAIN, _contract("待核对"))
    assert "分派" not in actions


def test_assign_button_for_admin():
    actions = visible_row_actions(ADMIN, _contract("待核对"))
    assert "分派" in actions


def test_retry_only_for_failed_contracts():
    assert "重试" in visible_row_actions(ADMIN, _contract("识别失败"))
    assert "重试" not in visible_row_actions(ADMIN, _contract("待核对"))
    assert "重试" not in visible_row_actions(ADMIN, _contract("已确认"))


def test_row_actions_base_set():
    actions = visible_row_actions(PLAIN, _contract("待核对"))
    assert actions == ["开始核对", "领取", "下载原件"]


def test_row_actions_admin_failed_contract():
    actions = visible_row_actions(ADMIN, _contract("识别失败"))
    assert actions == ["开始核对", "分派", "领取", "重试", "下载原件"]
