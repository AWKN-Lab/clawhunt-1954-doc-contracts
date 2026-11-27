# S5-DOC-025 合同核对任务列表页 · 最小可验证样品

ClawHunt #1954 投标样品：会员空间平台合同核对任务列表页 `/doc/contracts`
与上传、分派操作。页面逻辑的纯 Python 模型（标准库，无真实接口、
无真实数据库），用于投标前证明四条验收标准各自可测、且测试真能抓住回归。

正式交付为 React + TypeScript + TDesign 实现（见“正式交付说明”）；
浏览器截图在交付时由 Vitest + 真实渲染补齐，本样品以渲染状态快照
（`evidence/snapshots/*.html`，同一份状态既进测试断言、也落成文件）
作为截图的等价可验物。

## 一键复跑

```bash
bash setup.sh
```

预期输出：`SELFTEST: PASS`（pytest 全过 + 变异自证 PASS + MANIFEST 全 OK）。
本机实测：Python 3.12.3，pytest 见 `evidence/pytest-20261127.log`。

## 结构

| 位置 | 内容 |
|---|---|
| `src/doc_contracts/__init__.py` | 页面状态模型：Tab 角标、轮询、上传错误、分派权限 |
| `src/doc_contracts/mock_data.py` | 虚构 mock 数据：12 条合同，5 个 Tab |
| `src/doc_contracts/render.py` | 渲染状态快照（Tab 栏 / 上传报错）成静态 HTML |
| `tests/test_ac1_tabs.py` | AC1：5 个 Tab 角标与 mock 数据一致 |
| `tests/test_ac2_polling.py` | AC2：轮询 60 次后停止并出现刷新提示（假定时器） |
| `tests/test_ac3_upload.py` | AC3：上传 415 与 409 分别显示对应错误文案 |
| `tests/test_ac4_permissions.py` | AC4：无分派权限的 mock 用户看不到分派按钮 |
| `tests/test_page.py` | 通用行为：SLA 标签、识别进度、字段计数、快照完整性 |
| `scripts/mutation_check.py` | 变异自证：M1 禁用 60 次停止、M2 权限恒真，目标测试必须变红 |
| `scripts/make_manifest.py` | 生成 MANIFEST.sha256 |
| `evidence/` | 原始日志与渲染快照 |

## 验收标准逐条对照

1. **5 个 Tab 各有截图，数量角标与 mock 数据一致**——`tab_counts()` 按 mock
   数据逐条计数：待核对 5、核对中 2、已确认 2、已驳回 1、识别失败 2，共 12 条；
   快照 `evidence/snapshots/tabs.html` 含全部角标数字。
2. **轮询 60 次后停止请求并出现刷新提示（使用假定时器的组件测试）**——
   `JobPoller.tick()` 每轮发一次 `GET /api/doc/contracts/{id}/job`；
   第 60 轮后 `stopped=True`、`refresh_prompt=True`，再 tick 不再发请求；
   59 轮时无提示；提前完成时停止且无提示。
3. **上传 415 与 409 时分别显示对应错误文案（截图）**——415“不支持的文件类型：
   仅支持 PDF、Word（.doc/.docx）”，409“同名文件已存在：已有同名合同在处理中”；
   两条文案不同，各自只出现在自己的文件上；另有 413“文件过大”文案；
   快照 `evidence/snapshots/upload-errors.html` 含两条文案原文。
4. **无分派权限的 mock 用户看不到分派按钮（组件测试断言）**——
   `can_assign()` 只认 `contract:assign` 权限；无权限用户的行操作为
   开始核对、领取、下载原件；有权限用户多出分派；重试仅识别失败的合同可见。

## 正式交付说明

- 正式交付：React + TypeScript + TDesign 工作台页面 `/doc/contracts`，
  顶部 5 个 Tab 带数量角标；筛选栏（上传时间范围、处理人含「我的」「未分派」、
  仅看有阻断问题、关键词）；表格列按任务描述；行操作（开始核对、分派弹窗、
  领取、重试仅识别失败、下载原件）；「上传合同」按钮支持拖拽多文件，
  逐个上传并显示进度与 413 / 415 / 409 错误文案。
- 接口按 DOC-003、DOC-008、DOC-024 的结构先用 mock；识别进度每 5 秒轮询
  `GET /api/doc/contracts/{id}/job`，最多 60 次后停止并提示手动刷新。
- 交付物：列表页与上传组件代码、mock 数据、5 个 Tab 与上传报错的截图、
  Vitest 测试、README。
- 只用虚构测试数据，不出现客户名称与任何真实个人信息；配置与密钥只从
  环境变量读取；不得引入向境外发送数据的第三方 SDK。

## 已知限制

- 本样品是页面逻辑的 Python 模型，不是 React 实现；浏览器截图以渲染状态
  快照（HTML 文本）代替，正式交付时由 Vitest + 真实渲染补齐真实截图。
- 样品不含真实接口调用、不含真实数据库、不含 TDesign 组件；筛选栏、
  表格列、SLA 标签颜色等展示细节在正式交付中实现。
- 上传 413 上限按 50MB 写进文案（任务未给数字，正式交付时与核心团队确认）。
