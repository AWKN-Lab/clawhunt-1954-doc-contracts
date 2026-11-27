"""AC3：上传 415 与 409 时分别显示对应错误文案（截图）。

快照证据：evidence/snapshots/upload-errors.html（渲染状态快照）。
415 与 409 的文案必须不同，且各自包含状态码对应的关键信息。
"""

from doc_contracts import UPLOAD_ERRORS, UploadSession
from doc_contracts.render import render_upload_errors


def test_415_error_text():
    assert "不支持的文件类型" in UPLOAD_ERRORS[415]
    assert "PDF" in UPLOAD_ERRORS[415]


def test_409_error_text():
    assert "同名文件已存在" in UPLOAD_ERRORS[409]


def test_415_and_409_texts_differ():
    assert UPLOAD_ERRORS[415] != UPLOAD_ERRORS[409]


def test_413_error_text_exists():
    assert "文件过大" in UPLOAD_ERRORS[413]


def test_upload_415_shows_its_own_text():
    s = UploadSession()
    f = s.add_file("合同.txt", error_code=415)
    assert f["error_code"] == 415
    assert f["error_text"] == UPLOAD_ERRORS[415]
    assert "同名文件已存在" not in f["error_text"]


def test_upload_409_shows_its_own_text():
    s = UploadSession()
    f = s.add_file("服务合同-甲公司-2026-11.pdf", error_code=409)
    assert f["error_code"] == 409
    assert f["error_text"] == UPLOAD_ERRORS[409]
    assert "不支持的文件类型" not in f["error_text"]


def test_successful_file_has_no_error():
    s = UploadSession()
    f = s.add_file("合作意向书-丙企业-2026-11.pdf")
    assert f["error_code"] is None
    assert f["error_text"] is None
    assert s.errors() == []


def test_per_file_progress_and_errors_independent():
    s = UploadSession()
    s.add_file("a.pdf", error_code=415)
    s.add_file("b.pdf", error_code=409)
    s.add_file("c.pdf")
    s.set_progress("c.pdf", 100)
    assert len(s.errors()) == 2
    assert [f["name"] for f in s.errors()] == ["a.pdf", "b.pdf"]
    assert s.files[2]["progress"] == 100


def test_upload_snapshot_contains_both_error_texts():
    html = render_upload_errors()
    assert UPLOAD_ERRORS[415] in html
    assert UPLOAD_ERRORS[409] in html


def test_unknown_error_code_has_no_text():
    s = UploadSession()
    f = s.add_file("x.pdf", error_code=500)
    assert f["error_text"] is None
