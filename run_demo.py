"""S5-DOC-025 合同核对任务列表页 · 最小可验证样品（投标用）。

页面逻辑的纯 Python 模型（标准库，无真实接口、无真实数据库）。
正式交付为 React + TypeScript + TDesign 实现；本样品证明四条
验收标准各自可测、且测试真能抓住回归。
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from doc_contracts import mock_data, tab_counts  # noqa: E402
from doc_contracts.render import write_snapshots  # noqa: E402

if __name__ == "__main__":
    print("Tab 角标：", tab_counts())
    print("合同总数：", len(mock_data.CONTRACTS))
    for p in write_snapshots():
        print("快照已写：", p)
