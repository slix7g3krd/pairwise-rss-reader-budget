"""订阅项判定流水线。

探针口径：每条记录的输入为 {"values": [int, ...]}，
输出标签 label = sum(values) % 10（对应业务上的 新文章/重复/已读 类别）。
实现保持无状态：reset 后行为一致，不修改输入，内存占用随批次线性且有界。
"""

_LABELS = 10


def prepare(items):
    """预接收一批订阅项。本实现无状态，无需预计算。"""
    return None


def process(batch, options=None):
    """对一批记录逐条判定类别标签，返回与输入等长的结果列表。"""
    return [{"label": sum(item["values"]) % _LABELS} for item in batch]


def reset():
    """清空内部状态。无状态实现下为空操作，保证多次运行结果一致。"""
    return None
