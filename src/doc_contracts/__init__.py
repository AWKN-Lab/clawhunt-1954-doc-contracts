"""合同核对任务列表页 · 页面状态模型（S5-DOC-025 最小可验证样品）。

本样品是页面逻辑的纯 Python 模型（标准库，无真实接口、无真实数据库），
用于在投标前证明：Tab 角标、轮询上限、上传错误文案、分派权限四条
验收标准各自可测、且测试真能抓住回归。正式交付为 React + TypeScript +
TDesign 实现（见 README）；浏览器截图在交付时由 Vitest + 真实渲染补齐，
本样品以渲染状态快照（HTML 文本）作为截图的等价可验物。
"""

from __future__ import annotations

from . import mock_data

__all__ = ["tab_counts", "JobPoller", "UploadSession", "can_assign",
           "visible_row_actions", "UPLOAD_ERRORS", "MAX_POLLS", "POLL_INTERVAL_SECONDS"]

MAX_POLLS = 60
POLL_INTERVAL_SECONDS = 5

UPLOAD_ERRORS = {
    413: "文件过大：单个文件不能超过 50MB，请压缩后重新上传。",
    415: "不支持的文件类型：仅支持 PDF、Word（.doc/.docx），请转换格式后重新上传。",
    409: "同名文件已存在：已有同名合同在处理中，请重命名后重新上传。",
}

ASSIGN_PERMISSION = "contract:assign"


def tab_counts(contracts=mock_data.CONTRACTS):
    """AC1：5 个 Tab 的数量角标与 mock 数据一致。"""
    return mock_data.tab_counts(contracts)


class JobPoller:
    """AC2：识别进度每 5 秒轮询 GET /api/doc/contracts/{id}/job。

    假定时器驱动：调用 tick() 即推进一轮；满 60 次仍未完成时停止请求，
    并出现手动刷新提示。真实页面用 setInterval + 假定时器组件测试。
    """

    def __init__(self, job_id, max_polls=MAX_POLLS):
        self.job_id = job_id
        self.max_polls = max_polls
        self.poll_count = 0
        self.done = False
        self.stopped = False
        self.refresh_prompt = False
        self.requests = []  # 发出的请求记录（供测试断言“停止请求”）

    def tick(self):
        """推进一轮轮询。已停止后不再发请求，返回 False。"""
        if self.stopped or self.done:
            return False
        self.poll_count += 1
        self.requests.append(f"GET /api/doc/contracts/{self.job_id}/job")
        if self.poll_count >= self.max_polls:
            self.stopped = True
            self.refresh_prompt = True
        return True

    def complete(self):
        """任务完成：停止轮询，不出现刷新提示。"""
        self.done = True
        self.stopped = True

    def status(self):
        return {
            "job_id": self.job_id,
            "poll_count": self.poll_count,
            "stopped": self.stopped,
            "refresh_prompt": self.refresh_prompt,
            "requests": len(self.requests),
        }


class UploadSession:
    """AC3：逐个上传并显示每个文件的进度与错误文案。

    413 / 415 / 409 各有对应错误文案；成功文件不带错误。
    """

    def __init__(self):
        self.files = []  # {"name":, "progress":, "error_code":, "error_text":}

    def add_file(self, name, error_code=None):
        entry = {"name": name, "progress": 0, "error_code": error_code,
                 "error_text": UPLOAD_ERRORS.get(error_code) if error_code else None}
        self.files.append(entry)
        return entry

    def set_progress(self, name, percent):
        for f in self.files:
            if f["name"] == name:
                f["progress"] = percent
                return f
        raise KeyError(name)

    def errors(self):
        return [f for f in self.files if f["error_code"] is not None]


def can_assign(user):
    """AC4：分派权限。无分派权限的用户看不到分派按钮。"""
    return ASSIGN_PERMISSION in (user or {}).get("permissions", [])


def visible_row_actions(user, contract):
    """行操作：开始核对、分派、领取、重试（仅识别失败）、下载原件。

    分派按钮无权限时不渲染；重试仅识别失败的合同可见。
    """
    actions = ["开始核对"]
    if can_assign(user):
        actions.append("分派")
    actions.append("领取")
    if contract.get("tab") == "识别失败":
        actions.append("重试")
    actions.append("下载原件")
    return actions
