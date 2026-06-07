"""
topStock.modules.holiday — 节假日/交易日历模块
===============================================

对应 Java 后端: ``PythonHolidayController``
请求前缀: ``/pythonHoliday``

本模块提供 A 股市场交易日历相关的查询接口，包括:
    - 节假日列表
    - 判断某日是否为交易日
    - 获取前/后 N 个交易日列表
    - 批量获取交易日列表

接口统计:
    - GET  接口: 4 个
    - POST 接口: 1 个
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from topStock.base import _BaseClient


class HolidayModule:
    """
    节假日/交易日历模块。

    封装 ``/pythonHoliday`` 前缀下的全部 REST 接口。

    使用方式:
        >>> from topStock import StockClient
        >>> client = StockClient(token="xxx")
        >>>
        >>> # 判断某天是否为交易日
        >>> is_trade = client.holiday.get_trade_day(day="2024-02-09")
        >>>
        >>> # 获取前 5 个交易日
        >>> days = client.holiday.get_before_last_day_list(days=5)
        >>>
        >>> # 获取后 5 个交易日
        >>> days = client.holiday.get_after_last_day_list(days=5)
    """

    _PREFIX: str = "pythonHoliday"

    def __init__(self, base: _BaseClient) -> None:
        self._base: _BaseClient = base

    # -------------------------------------------------------------------------
    # 节假日列表
    # -------------------------------------------------------------------------

    def show_list(self) -> Dict[str, Any]:
        """
        获取全部节假日列表。

        对应 Java 端: ``showList()``

        请求方式: GET ``/pythonHoliday/showList``

        返回:
            dict: 节假日列表，每条通常包含:
                - 日期
                - 节假日名称（如 ``春节``、``国庆节``）
                - 类型（法定假日/调休工作日）
        """
        return self._base.get(f"{self._PREFIX}/showList")

    # -------------------------------------------------------------------------
    # 交易日判断
    # -------------------------------------------------------------------------

    def get_trade_day(self, day: str) -> Dict[str, Any]:
        """
        判断指定日期是否为交易日。

        对应 Java 端 GET 重载: ``getTradeDay(@PathVariable String day)``

        请求方式: GET ``/pythonHoliday/getTradeDay/{day}``

        参数:
            day (str): 日期字符串，格式通常为 ``YYYY-MM-DD`` 或 ``YYYYMMDD``。

        返回:
            dict: 判断结果，data 字段通常含义:
                - ``1`` : 是交易日
                - ``0`` : 非交易日（周末/节假日）

        示例:
            >>> result = client.holiday.get_trade_day("2024-02-09")
            >>> print(result.get("data"))  # 1 或 0
        """
        return self._base.get(f"{self._PREFIX}/getTradeDay/{day}")

    # -------------------------------------------------------------------------
    # 前后交易日列表
    # -------------------------------------------------------------------------

    def get_before_last_day_list(self, days: int) -> Dict[str, Any]:
        """
        获取往前数 N 个交易日的日期列表。

        对应 Java 端: ``getBeforeLastDayList(@PathVariable Integer days)``

        请求方式: GET ``/pythonHoliday/getBeforeLastDayList/{days}``

        参数:
            days (int): 往前回溯的交易日数量，如 ``5`` 表示最近 5 个交易日。

        返回:
            dict: 日期字符串列表（按时间倒序或正序，以服务端为准）。

        示例:
            >>> result = client.holiday.get_before_last_day_list(5)
            >>> print(result.get("data"))  # ['2024-01-10', '2024-01-09', ...]
        """
        return self._base.get(f"{self._PREFIX}/getBeforeLastDayList/{days}")

    def get_after_last_day_list(self, days: int) -> Dict[str, Any]:
        """
        获取往后数 N 个交易日的日期列表。

        对应 Java 端: ``getAfterLastDayList(@PathVariable Integer days)``

        请求方式: GET ``/pythonHoliday/getAfterLastDayList/{days}``

        参数:
            days (int): 往后推算的交易日数量。

        返回:
            dict: 日期字符串列表。
        """
        return self._base.get(f"{self._PREFIX}/getAfterLastDayList/{days}")

    # -------------------------------------------------------------------------
    # 批量获取交易日
    # -------------------------------------------------------------------------

    def get_trade_days(
        self,
        start_date: str,
        end_date: str,
    ) -> Dict[str, Any]:
        """
        批量获取指定日期范围内的全部交易日。

        对应 Java 端 POST 重载: ``getTradeDay(@RequestBody DateRo dateRo)``

        请求方式: POST ``/pythonHoliday/getTradeDay``

        参数:
            start_date (str): 开始日期。
            end_date (str): 结束日期。

        返回:
            dict: 交易日字符串列表。

        示例:
            >>> result = client.holiday.get_trade_days("2024-01-01", "2024-01-31")
            >>> print(result.get("data"))  # ['2024-01-02', '2024-01-03', ...]
        """
        body = {"startDate": start_date, "endDate": end_date}
        return self._base.post(f"{self._PREFIX}/getTradeDay", json_body=body)
