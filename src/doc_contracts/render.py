"""渲染状态快照：把 Tab 栏与上传报错状态渲染成静态 HTML。

正式交付的浏览器截图由 Vitest + 真实渲染补齐；本样品的快照是
“截图的等价可验物”——同一份状态既进测试断言，也落成 HTML 文件，
人工可打开核对角标数字与错误文案逐字一致。
"""

from __future__ import annotations

from pathlib import Path

from . import mock_data
from . import tab_counts, UploadSession

SNAPSHOT_DIR = Path(__file__).resolve().parents[2] / "evidence" / "snapshots"


def render_tab_bar(counts=None):
    counts = counts if counts is not None else tab_counts()
    items = "".join(
        f'<span class="tab">{tab}<span class="badge">{counts[tab]}</span></span>'
        for tab in mock_data.TABS
    )
    summary = "、".join(f"{tab} {counts[tab]}" for tab in mock_data.TABS)
    return (
        "<!DOCTYPE html><html lang=\"zh-CN\"><head><meta charset=\"utf-8\">"
        "<title>合同核对任务列表 - Tab 栏快照</title></head><body>"
        f"<div class=\"tab-bar\">{items}</div>"
        f"<p>数量角标与 mock 数据一致：{summary}。</p>"
        "</body></html>\n"
    )


def render_upload_errors(session=None):
    session = session or _demo_upload_session()
    rows = "".join(
        f'<div class="file"><span class="name">{f["name"]}</span>'
        f'<span class="progress">{f["progress"]}%</span>'
        + (f'<span class="error">{f["error_text"]}</span>' if f["error_text"] else "")
        + "</div>"
        for f in session.files
    )
    return (
        "<!DOCTYPE html><html lang=\"zh-CN\"><head><meta charset=\"utf-8\">"
        "<title>上传合同 - 报错状态快照</title></head><body>"
        f"<div class=\"upload-list\">{rows}</div>"
        "</body></html>\n"
    )


def _demo_upload_session():
    s = UploadSession()
    s.add_file("服务合同-甲公司-2026-11.pdf", error_code=415)
    s.add_file("租赁协议-乙场地-2026-11.pdf", error_code=409)
    s.add_file("合作意向书-丙企业-2026-11.pdf")
    s.set_progress("合作意向书-丙企业-2026-11.pdf", 100)
    return s


def write_snapshots(directory=SNAPSHOT_DIR):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    tab_path = directory / "tabs.html"
    upload_path = directory / "upload-errors.html"
    tab_path.write_text(render_tab_bar(), encoding="utf-8")
    upload_path.write_text(render_upload_errors(), encoding="utf-8")
    return [tab_path, upload_path]


if __name__ == "__main__":
    for p in write_snapshots():
        print(f"wrote {p}")
