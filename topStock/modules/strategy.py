"""
topStock.modules.strategy — 策略选股模块
==========================================

对应 Java 后端: ``PythonStrategyController``
请求前缀: ``/pythonStrategy``

本模块提供策略选股相关的数据查询接口，包括:
    - 按日期获取策略选股结果
"""

from __future__ import annotations

from typing import Any, Dict

from topStock.base import _BaseClient


class StrategyModule:
    """
    策略选股模块。

    封装 ``/pythonStrategy`` 前缀下的全部 REST 接口。

    使用方式:
        >>> from topStock import StockClient
        >>> client = StockClient(token="xxx")
        >>>
        >>> # 获取 2024-01-15 的策略选股结果
        >>> result = client.strategy.get_choose(date="2024-01-15")
    """

    _PREFIX: str = "pythonStrategy"

    def __init__(self, base: _BaseClient) -> None:
        """
        初始化策略模块。

        参数:
            base (_BaseClient): 底层 HTTP 客户端实例。
        """
        self._base: _BaseClient = base

    # -------------------------------------------------------------------------
    # 接口方法
    # -------------------------------------------------------------------------

    def get_choose(self, date: str) -> Dict[str, Any]:
        """
        按日期获取策略选股结果。

        对应 Java 端: ``PythonStrategyController.getChoose(@PathVariable String date)``

        请求方式: GET ``/pythonStrategy/getChoose/{date}``

        参数:
            date (str):
                日期字符串，格式通常为 ``YYYY-MM-DD`` 或 ``YYYYMMDD``，
                具体格式以服务端要求为准。

        返回:
            dict: 策略选股结果列表，每条记录通常包含:
                - 股票代码、名称
                - 策略类型、触发条件
                - 入选时间

        异常:
            RequestError: 网络请求异常。
            ApiError: 服务端返回错误（如日期格式非法）。

        示例:
            >>> result = client.strategy.get_choose("2024-01-15")
        """
        return self._base.get(f"{self._PREFIX}/getChoose/{date}")
