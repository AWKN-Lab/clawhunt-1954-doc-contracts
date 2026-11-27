# ACCEPTANCE-EVIDENCE.md — #1954 验收证据（逐字内联）

样品仓：https://github.com/AWKN-Lab/clawhunt-1954-doc-contracts
一键复跑：`bash setup.sh` → `SELFTEST: PASS`

## AC1：5 个 Tab 各有截图，数量角标与 mock 数据一致

- 角标（`tab_counts()` 按 mock 数据逐条计数）：待核对 5、核对中 2、已确认 2、
  已驳回 1、识别失败 2；合计 12 条合同。
- 快照：`evidence/snapshots/tabs.html`，含全部 5 个 Tab 与角标数字原文。
- 测试：`tests/test_ac1_tabs.py` 7 项全过。

## AC2：轮询 60 次后停止请求并出现刷新提示（使用假定时器的组件测试）

- `JobPoller.tick()` 每轮发一次 `GET /api/doc/contracts/{id}/job`；
  第 60 轮后 `stopped=True`、`refresh_prompt=True`，再 tick 不再发请求；
  59 轮时无提示；提前完成时停止且无提示。
- 测试：`tests/test_ac2_polling.py` 8 项全过。
- 变异 M1（禁用 60 次停止判定）：`test_polling_stops_after_sixty_ticks`
  在 `assert p.stopped is True` 处变红，1 failed。

## AC3：上传 415 与 409 时分别显示对应错误文案（截图）

- 415 文案原文：`不支持的文件类型：仅支持 PDF、Word（.doc/.docx），请转换格式后重新上传。`
- 409 文案原文：`同名文件已存在：已有同名合同在处理中，请重命名后重新上传。`
- 两条文案不同，各自只出现在自己的文件上；另有 413 文案：
  `文件过大：单个文件不能超过 50MB，请压缩后重新上传。`
- 快照：`evidence/snapshots/upload-errors.html`，含两条文案原文。
- 测试：`tests/test_ac3_upload.py` 10 项全过。

## AC4：无分派权限的 mock 用户看不到分派按钮（组件测试断言）

- `can_assign()` 只认 `contract:assign` 权限；无权限用户的行操作为
  开始核对、领取、下载原件；有权限用户多出分派；重试仅识别失败的合同可见。
- 测试：`tests/test_ac4_permissions.py` 8 项全过。
- 变异 M2（权限判定恒真）：`test_no_assign_button_for_plain_user`
  在 `assert "分派" not in actions` 处变红，1 failed。

## 一键复跑原始输出

```
42 passed in 0.06s
MUTATION CHECK: PASS
SELFTEST: PASS
```

完整日志：`evidence/pytest-20261127.log`、`evidence/mutation-20261127.log`、
`evidence/selftest-setup-sh-20261127.log`。

## 已知限制

- 本样品是页面逻辑的 Python 模型，不是 React 实现；浏览器截图以渲染状态
  快照（HTML 文本）代替，正式交付时由 Vitest + 真实渲染补齐真实截图。
- 上传 413 上限按 50MB 写进文案（任务未给数字，正式交付时与核心团队确认）。
