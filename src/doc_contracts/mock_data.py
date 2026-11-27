"""虚构 mock 数据：合同核对任务列表（S5-DOC-025 样品）。

只用虚构数据，不出现客户名称与任何真实个人信息。
5 个 Tab：待核对、核对中、已确认、已驳回、识别失败。
"""

from __future__ import annotations

TABS = ["待核对", "核对中", "已确认", "已驳回", "识别失败"]


def _contract(cid, name, tab, uploader, progress=None, red=0, total=0,
              handler=None, wait_minutes=0, sla="正常"):
    return {
        "id": cid,
        "filename": name,
        "tab": tab,
        "uploader": uploader,
        "progress": progress,  # {"stage": str, "percent": int} 或 None
        "red_fields": red,
        "total_fields": total,
        "handler": handler,
        "wait_minutes": wait_minutes,
        "sla": sla,  # 正常 / 即将超时 / 已超时
    }


CONTRACTS = [
    _contract("c-001", "服务合同-甲公司-2026-11.pdf", "待核对", "张三",
              red=2, total=18, wait_minutes=35, sla="正常"),
    _contract("c-002", "租赁协议-乙场地-2026-11.pdf", "待核对", "李四",
              red=0, total=12, wait_minutes=120, sla="即将超时"),
    _contract("c-003", "合作意向书-丙企业-2026-11.pdf", "待核对", "王五",
              red=1, total=9, wait_minutes=400, sla="已超时"),
    _contract("c-004", "采购合同-丁供应商-2026-11.pdf", "核对中", "张三",
              progress={"stage": "字段识别", "percent": 45},
              red=0, total=15, handler="赵六", wait_minutes=20, sla="正常"),
    _contract("c-005", "服务合同-戊公司-2026-11.pdf", "核对中", "李四",
              progress={"stage": "条款比对", "percent": 80},
              red=3, total=21, handler="赵六", wait_minutes=55, sla="正常"),
    _contract("c-006", "租赁协议-己场地-2026-11.pdf", "已确认", "王五",
              red=0, total=11, handler="赵六", wait_minutes=10, sla="正常"),
    _contract("c-007", "合作协议-庚企业-2026-11.pdf", "已确认", "张三",
              red=0, total=14, handler="钱七", wait_minutes=8, sla="正常"),
    _contract("c-008", "采购合同-辛供应商-2026-11.pdf", "已驳回", "李四",
              red=5, total=16, handler="赵六", wait_minutes=90, sla="已超时"),
    _contract("c-009", "服务合同-壬公司-2026-11.pdf", "识别失败", "王五",
              red=0, total=0, wait_minutes=15, sla="正常"),
    _contract("c-010", "租赁协议-癸场地-2026-11.pdf", "识别失败", "张三",
              red=0, total=0, wait_minutes=25, sla="正常"),
    _contract("c-011", "合作意向书-子企业-2026-11.pdf", "待核对", "李四",
              red=0, total=7, wait_minutes=5, sla="正常"),
    _contract("c-012", "服务合同-丑公司-2026-11.pdf", "待核对", "王五",
              red=4, total=20, wait_minutes=300, sla="已超时"),
]


def tab_counts(contracts=CONTRACTS):
    """每个 Tab 的数量角标：按 mock 数据逐条计数。"""
    counts = {tab: 0 for tab in TABS}
    for c in contracts:
        counts[c["tab"]] += 1
    return counts
