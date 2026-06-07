"""
yuestock.modules.trade — 股票交易模块
=======================================

对应 Java 后端: ``PythonTradeController``
请求前缀: ``/pythonTrade``

本模块提供与股票交易相关的数据查询接口，包括:
    - 当日成交记录
    - 历史成交记录（分页）
    - 账户资金概况
    - 当前持仓明细

说明:
    所有接口均为 **GET** 请求，无需额外参数。
    返回的数据结构由服务端决定，SDK 原样返回 JSON 字典。
"""

from __future__ import annotations

from typing import Any, Dict

from yuestock.base import _BaseClient


class TradeModule:
    """
    股票交易模块。

    封装 ``/pythonTrade`` 前缀下的全部 REST 接口。

    使用方式:
        >>> from yuestock import StockClient
        >>> client = StockClient(token="xxx")
        >>>
        >>> # 获取当日成交记录
        >>> deals = client.trade.deal()
        >>>
        >>> # 获取历史成交记录（分页）
        >>> history = client.trade.deal_history()
        >>>
        >>> # 获取账户资金
        >>> money = client.trade.money()
        >>>
        >>> # 获取当前持仓
        >>> position = client.trade.position()
    """

    # Java 端 Controller 的 @RequestMapping 前缀
    _PREFIX: str = "pythonTrade"

    def __init__(self, base: _BaseClient) -> None:
        """
        初始化交易模块。

        参数:
            base (_BaseClient): 底层 HTTP 客户端实例，由 StockClient 传入。
        """
        self._base: _BaseClient = base

    # -------------------------------------------------------------------------
    # 接口方法
    # -------------------------------------------------------------------------

    def deal(self) -> Dict[str, Any]:
        """
        获取当日成交记录。

        对应 Java 端: ``PythonTradeController.deal()``

        请求方式: GET ``/pythonTrade/deal``

        返回:
            dict: 服务端返回的 JSON 数据，结构示例如下::

                {
                    "success": True,
                    "data": [
                        {
                            "code": "000001",
                            "name": "平安银行",
                            "dealType": "买入",
                            "price": 10.50,
                            "amount": 1000,
                            "dealTime": "2024-01-15 10:30:00"
                        },
                        ...
                    ]
                }

        异常:
            RequestError: 网络请求异常。
            ApiError: 服务端返回错误。
        """
        return self._base.get(f"{self._PREFIX}/deal")

    def deal_history(self) -> Dict[str, Any]:
        """
        获取历史成交记录（分页）。

        对应 Java 端: ``PythonTradeController.dealHistory()``

        请求方式: GET ``/pythonTrade/dealHistory``

        返回:
            dict: 分页格式的历史成交记录，包含 ``list``、``total``、``pageNum`` 等字段。

        异常:
            RequestError: 网络请求异常。
            ApiError: 服务端返回错误。
        """
        return self._base.get(f"{self._PREFIX}/dealHistory")

    def money(self) -> Dict[str, Any]:
        """
        获取账户资金概况。

        对应 Java 端: ``PythonTradeController.money()``

        请求方式: GET ``/pythonTrade/money``

        返回:
            dict: 账户资金信息，通常包含:
                - 总资产
                - 可用资金
                - 冻结资金
                - 持仓市值
                - 当日盈亏

        异常:
            RequestError: 网络请求异常。
            ApiError: 服务端返回错误。
        """
        return self._base.get(f"{self._PREFIX}/money")

    def position(self) -> Dict[str, Any]:
        """
        获取当前持仓明细。

        对应 Java 端: ``PythonTradeController.position()``

        请求方式: GET ``/pythonTrade/position``

        返回:
            dict: 持仓列表，每条记录通常包含:
                - 股票代码、名称
                - 持仓数量、成本价
                - 当前价、盈亏比例
                - 市值、可卖数量

        异常:
            RequestError: 网络请求异常。
            ApiError: 服务端返回错误。
        """
        return self._base.get(f"{self._PREFIX}/position")
