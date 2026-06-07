"""
topStock.modules.stock_history — 股票历史行情模块
===================================================

对应 Java 后端: ``PythonStockHistoryController``
请求前缀: ``/pythonStockHistory``

本模块提供股票历史行情数据查询，支持多种粒度:
    - 分钟线（60 分钟）
    - 日线（含技术指标）
    - 周线
    - 月线
    - 按日期批量查询

注意事项:
    - ``get_last_history`` 有两个重载（按结束日期 / 按数量），
      Python 端合并为一个方法，通过参数类型区分。
    - 服务端返回的数据结构可能包含原始行情 + 技术指标（MACD、KDJ、BOLL 等），
      具体字段以实际返回为准。
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Union

from topStock.base import _BaseClient


class StockHistoryModule:
    """
    股票历史行情模块。

    封装 ``/pythonStockHistory`` 前缀下的全部 REST 接口。

    使用方式:
        >>> from topStock import StockClient
        >>> client = StockClient(token="xxx")
        >>>
        >>> # 获取某股票分钟线
        >>> minute = client.stock_history.get_minute_data(code="000001")
        >>>
        >>> # 获取收盘价序列
        >>> closes = client.stock_history.get_close_price(code="000001")
        >>>
        >>> # 获取最近 N 条日线
        >>> daily = client.stock_history.get_last_history(code="000001", count=30)
        >>>
        >>> # 获取最近 N 条周线
        >>> weekly = client.stock_history.get_last_week_history(code="000001", count=10)
    """

    _PREFIX: str = "pythonStockHistory"

    def __init__(self, base: _BaseClient) -> None:
        self._base: _BaseClient = base

    # -------------------------------------------------------------------------
    # 分钟线
    # -------------------------------------------------------------------------

    def get_minute_data(
        self,
        code: str,
        date: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        获取股票分钟线数据（60 分钟级别）。

        对应 Java 端两个重载:
            - ``getMinuteData(@PathVariable String code)``
            - ``getMinuteData(@PathVariable String date, @PathVariable String code)``

        请求方式: GET
            - ``/pythonStockHistory/getMinuteData/{code}``
            - ``/pythonStockHistory/getMinuteData/{date}/{code}``

        参数:
            code (str): 股票代码，如 ``000001``、``sh600519``。
            date (str, optional): 指定日期。不传则查询最新数据。

        返回:
            dict: 分钟线数据列表，通常包含:
                - open/high/low/close（开盘价/最高价/最低价/收盘价）
                - volume（成交量）
                - time（时间戳）

        示例:
            >>> # 最新分钟线
            >>> data = client.stock_history.get_minute_data("000001")
            >>>
            >>> # 指定日期的分钟线
            >>> data = client.stock_history.get_minute_data("000001", date="2024-01-15")
        """
        if date:
            return self._base.get(f"{self._PREFIX}/getMinuteData/{date}/{code}")
        return self._base.get(f"{self._PREFIX}/getMinuteData/{code}")

    # -------------------------------------------------------------------------
    # 收盘价序列
    # -------------------------------------------------------------------------

    def get_close_price(self, code: str) -> Dict[str, Any]:
        """
        获取指定股票的收盘价序列。

        对应 Java 端: ``getClosePrice(@RequestParam String code)``

        请求方式: GET ``/pythonStockHistory/getClosePrice``

        参数:
            code (str): 股票代码。

        返回:
            dict: 收盘价列表，data 字段通常为 ``List[float]``。

        示例:
            >>> result = client.stock_history.get_close_price("000001")
            >>> prices = result.get("data", [])
        """
        return self._base.get(f"{self._PREFIX}/getClosePrice", params={"code": code})

    # -------------------------------------------------------------------------
    # 批量历史查询
    # -------------------------------------------------------------------------

    def get_all_history_by_date(self, date: str) -> Dict[str, Any]:
        """
        按日期获取全部股票的历史行情。

        对应 Java 端: ``getAllHistoryByDate(@PathVariable String date)``

        请求方式: GET ``/pythonStockHistory/getAllHistoryByDate/{date}``

        参数:
            date (str): 日期字符串。

        返回:
            dict: 当日全部股票的历史行情列表。
        """
        return self._base.get(f"{self._PREFIX}/getAllHistoryByDate/{date}")

    def get_last_all_history(self) -> Dict[str, Any]:
        """
        获取最近一个交易日的全部股票历史行情。

        对应 Java 端: ``getLastAllHistory()``

        请求方式: GET ``/pythonStockHistory/getLastAllHistory``

        返回:
            dict: 最近交易日的全部股票行情列表。
        """
        return self._base.get(f"{self._PREFIX}/getLastAllHistory")

    # -------------------------------------------------------------------------
    # 日线历史（含技术指标）
    # -------------------------------------------------------------------------

    def get_last_history(
        self,
        code: str,
        *,
        end_date: Optional[str] = None,
        count: Optional[int] = None,
    ) -> Dict[str, Any]:
        """
        获取股票最近的历史行情（日线）。

        对应 Java 端两个重载:
            - ``getLastHistory(@PathVariable String code, @PathVariable String endDate)``
            - ``getLastHistory(@PathVariable String code, @PathVariable Integer count)``

        请求方式: GET
            - ``/pythonStockHistory/getLastHistory/{code}/{endDate}``
            - ``/pythonStockHistory/getLastHistory/{code}/{count}``

        参数（互斥，二选一）:
            code (str): 股票代码。
            end_date (str): 查询截至日期（格式 ``YYYY-MM-DD``）。
            count (int): 查询最近 N 条记录。

        返回:
            dict: 日线历史数据，可能包含技术指标字段:
                - macd、kdj、boll、dmi 等

        异常:
            ValueError: end_date 和 count 同时传入或同时未传入时抛出。

        示例:
            >>> # 按数量查询最近 30 条
            >>> data = client.stock_history.get_last_history("000001", count=30)
            >>>
            >>> # 按日期查询截至 2024-01-15
            >>> data = client.stock_history.get_last_history("000001", end_date="2024-01-15")
        """
        if end_date is not None and count is not None:
            raise ValueError("end_date 和 count 只能传入其一")
        if end_date is not None:
            return self._base.get(f"{self._PREFIX}/getLastHistory/{code}/{end_date}")
        if count is not None:
            return self._base.get(f"{self._PREFIX}/getLastHistory/{code}/{count}")
        raise ValueError("必须传入 end_date 或 count 其中之一")

    def history(
        self,
        page_num: int = 1,
        page_size: int = 20,
        code: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        分页查询股票历史行情。

        对应 Java 端: ``history(@RequestBody PageBasicCodeDateRo pageBasicCodeDateRo)``

        请求方式: POST ``/pythonStockHistory/history``

        参数:
            page_num (int): 页码，默认 1。
            page_size (int): 每页条数，默认 20。
            code (str, optional): 股票代码。
            start_date (str, optional): 开始日期。
            end_date (str, optional): 结束日期。

        返回:
            dict: 分页格式的历史行情数据。
        """
        body = {
            "pageNum": page_num,
            "pageSize": page_size,
            "code": code,
            "startDate": start_date,
            "endDate": end_date,
        }
        return self._base.post(f"{self._PREFIX}/history", json_body=body)

    # -------------------------------------------------------------------------
    # 周线 / 月线
    # -------------------------------------------------------------------------

    def get_last_week_history(self, code: str, count: int) -> Dict[str, Any]:
        """
        获取股票最近 N 条周线数据。

        对应 Java 端: ``getLastWeekHistory(@PathVariable String code, @PathVariable Integer count)``

        请求方式: GET ``/pythonStockHistory/getLastWeekHistory/{code}/{count}``

        参数:
            code (str): 股票代码。
            count (int): 查询条数。

        返回:
            dict: 周线数据列表。
        """
        return self._base.get(f"{self._PREFIX}/getLastWeekHistory/{code}/{count}")

    def get_last_month_history(self, code: str, count: int) -> Dict[str, Any]:
        """
        获取股票最近 N 条月线数据。

        对应 Java 端: ``getLastMonthHistory(@PathVariable String code, @PathVariable Integer count)``

        请求方式: GET ``/pythonStockHistory/getLastMonthHistory/{code}/{count}``

        参数:
            code (str): 股票代码。
            count (int): 查询条数。

        返回:
            dict: 月线数据列表。
        """
        return self._base.get(f"{self._PREFIX}/getLastMonthHistory/{code}/{count}")
