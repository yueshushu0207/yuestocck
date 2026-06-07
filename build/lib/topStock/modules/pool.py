"""
topStock.modules.pool — 股票池模块
====================================

对应 Java 后端: ``PythonPoolController``
请求前缀: ``/pythonPool``

本模块提供各类股票池的数据查询，包括:
    - 涨停池（含类型枚举）
    - 异动池（含类型枚举）
    - 龙虎榜池

接口统计:
    - GET  接口: 2 个（类型枚举）
    - POST 接口: 3 个（数据查询）
"""

from __future__ import annotations

from typing import Any, Dict, Optional

from topStock.base import _BaseClient


class PoolModule:
    """
    股票池模块。

    封装 ``/pythonPool`` 前缀下的全部 REST 接口。

    使用方式:
        >>> from topStock import StockClient
        >>> client = StockClient(token="xxx")
        >>>
        >>> # 获取涨停池类型
        >>> types = client.pool.list_pool_type()
        >>>
        >>> # 查询涨停池数据
        >>> pool = client.pool.list_pool(date="2024-01-15")
        >>>
        >>> # 查询龙虎榜
        >>> lhb = client.pool.list_lhb(date="2024-01-15")
    """

    _PREFIX: str = "pythonPool"

    def __init__(self, base: _BaseClient) -> None:
        self._base: _BaseClient = base

    # -------------------------------------------------------------------------
    # 涨停池
    # -------------------------------------------------------------------------

    def list_pool_type(self) -> Dict[str, Any]:
        """
        获取涨停池的类型枚举列表。

        对应 Java 端: ``listPoolType()``

        请求方式: GET ``/pythonPool/listPoolType``

        返回:
            dict: 涨停池类型列表，每条通常包含:
                - type（类型编码）
                - name（类型名称，如 ``首板``、``连板``、``炸板`` 等）
        """
        return self._base.get(f"{self._PREFIX}/listPoolType")

    def list_pool(
        self,
        date: Optional[str] = None,
        code: Optional[str] = None,
        page_num: int = 1,
        page_size: int = 20,
    ) -> Dict[str, Any]:
        """
        查询涨停池数据（分页）。

        对应 Java 端: ``listPool(@RequestBody BasicCodeDateRo basicCodeDateRo)``

        请求方式: POST ``/pythonPool/listPool``

        参数:
            date (str, optional): 日期。
            code (str, optional): 股票代码。
            page_num (int): 页码，默认 1。
            page_size (int): 每页条数，默认 20。

        返回:
            dict: 涨停池数据列表，每条通常包含:
                - 股票代码、名称
                - 涨停时间、封单金额
                - 涨停类型（首板/连板等）
                - 连板天数、开板次数
        """
        body = {
            "date": date,
            "code": code,
            "pageNum": page_num,
            "pageSize": page_size,
        }
        return self._base.post(f"{self._PREFIX}/listPool", json_body=body)

    # -------------------------------------------------------------------------
    # 异动池
    # -------------------------------------------------------------------------

    def list_yd_type(self) -> Dict[str, Any]:
        """
        获取异动池的类型枚举列表。

        对应 Java 端: ``listYdType()``

        请求方式: GET ``/pythonPool/listYdType``

        返回:
            dict: 异动类型列表，如 ``大幅拉升``、``急速下跌``、``量价齐升`` 等。
        """
        return self._base.get(f"{self._PREFIX}/listYdType")

    def list_yd(
        self,
        date: Optional[str] = None,
        code: Optional[str] = None,
        page_num: int = 1,
        page_size: int = 20,
    ) -> Dict[str, Any]:
        """
        查询异动池数据（分页）。

        对应 Java 端: ``listYd(@RequestBody PageBasicCodeDateRo pageBasicCodeDateRo)``

        请求方式: POST ``/pythonPool/listYd``

        参数:
            date (str, optional): 日期。
            code (str, optional): 股票代码。
            page_num (int): 页码，默认 1。
            page_size (int): 每页条数，默认 20。

        返回:
            dict: 异动池数据列表，每条通常包含:
                - 股票代码、名称
                - 异动类型、异动时间
                - 涨跌幅、成交量变化
        """
        body = {
            "date": date,
            "code": code,
            "pageNum": page_num,
            "pageSize": page_size,
        }
        return self._base.post(f"{self._PREFIX}/listYd", json_body=body)

    # -------------------------------------------------------------------------
    # 龙虎榜池
    # -------------------------------------------------------------------------

    def list_lhb(
        self,
        date: Optional[str] = None,
        code: Optional[str] = None,
        page_num: int = 1,
        page_size: int = 20,
    ) -> Dict[str, Any]:
        """
        查询龙虎榜数据（分页）。

        对应 Java 端: ``listLhb(@RequestBody PageBasicCodeDateRo pageBasicCodeDateRo)``

        请求方式: POST ``/pythonPool/listLhb``

        参数:
            date (str, optional): 日期。
            code (str, optional): 股票代码。
            page_num (int): 页码，默认 1。
            page_size (int): 每页条数，默认 20。

        返回:
            dict: 龙虎榜数据列表，每条通常包含:
                - 股票代码、名称
                - 上榜原因（如 ``日涨幅偏离值达7%``）
                - 买入/卖出金额最大的营业部
                - 净买入额、成交额
        """
        body = {
            "date": date,
            "code": code,
            "pageNum": page_num,
            "pageSize": page_size,
        }
        return self._base.post(f"{self._PREFIX}/listLhb", json_body=body)
