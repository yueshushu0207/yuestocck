"""
yuestock.modules.bk — 板块/概念/地域模块
=========================================

对应 Java 后端: ``PythonBkController``
请求前缀: ``/pythonBk``

本模块提供 A 股市场板块相关的数据查询，包括:
    - 板块列表（行业板块 / 概念板块 / 地域板块）
    - 板块历史行情查询（按关键词 / 按代码 / 分页）
    - 板块关联股票查询
    - 板块内个股历史行情
    - 板块周线 / 月线数据

接口统计:
    - GET  接口: 9 个
    - POST 接口: 1 个
"""

from __future__ import annotations

from typing import Any, Dict, Optional

from yuestock.base import _BaseClient


class BkModule:
    """
    板块/概念/地域行情模块。

    封装 ``/pythonBk`` 前缀下的全部 REST 接口。

    使用方式:
        >>> from yuestock import StockClient
        >>> client = StockClient(token="xxx")
        >>>
        >>> # 获取行业板块列表
        >>> bks = client.bk.list_bk()
        >>>
        >>> # 搜索板块历史行情
        >>> history = client.bk.find_history_by_code(keyword="半导体")
        >>>
        >>> # 获取板块关联股票
        >>> stocks = client.bk.find_relation_stock(code="880952")
    """

    _PREFIX: str = "pythonBk"

    def __init__(self, base: _BaseClient) -> None:
        self._base: _BaseClient = base

    # -------------------------------------------------------------------------
    # 板块列表
    # -------------------------------------------------------------------------

    def list_bk(self) -> Dict[str, Any]:
        """
        获取行业板块列表。

        对应 Java 端: ``listBk()``

        请求方式: GET ``/pythonBk/listBk``

        返回:
            dict: 行业板块列表，每条通常包含:
                - 板块代码、板块名称
                - 涨跌幅、领涨股等
        """
        return self._base.get(f"{self._PREFIX}/listBk")

    def list_gn(self) -> Dict[str, Any]:
        """
        获取概念板块列表。

        对应 Java 端: ``listGn()``

        请求方式: GET ``/pythonBk/listGn``

        返回:
            dict: 概念板块列表。
        """
        return self._base.get(f"{self._PREFIX}/listGn")

    def list_dy(self) -> Dict[str, Any]:
        """
        获取地域板块列表。

        对应 Java 端: ``listDy()``

        请求方式: GET ``/pythonBk/listDy``

        返回:
            dict: 地域板块列表（按省份/城市划分）。
        """
        return self._base.get(f"{self._PREFIX}/listDy")

    # -------------------------------------------------------------------------
    # 板块历史行情
    # -------------------------------------------------------------------------

    def find_history_by_code(self, keyword: str) -> Dict[str, Any]:
        """
        按关键词搜索板块历史行情。

        对应 Java 端: ``findHistoryByCode(@RequestParam String keyword)``

        请求方式: GET ``/pythonBk/findHistoryByCode``

        参数:
            keyword (str): 板块名称关键词，如 ``半导体``、``人工智能``。

        返回:
            dict: 匹配板块的历史行情列表。
        """
        return self._base.get(
            f"{self._PREFIX}/findHistoryByCode", params={"keyword": keyword}
        )

    def find_history(
        self,
        code: Optional[str] = None,
        page_num: int = 1,
        page_size: int = 20,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        查询板块历史行情（支持按代码精确查询或分页查询）。

        对应 Java 端两个重载:
            - POST ``findHistory(@RequestBody StockBKMoneyStatRo)``
            - GET  ``findHistory(@PathVariable String code)``

        请求方式:
            - 当 ``code`` 传入时，使用 GET ``/pythonBk/findHistory/{code}``
            - 否则使用 POST ``/pythonBk/findHistory``

        参数:
            code (str, optional): 板块代码。传入则按代码精确查询。
            page_num (int): 页码，默认 1（仅 POST 分页时有效）。
            page_size (int): 每页条数，默认 20。
            start_date (str, optional): 开始日期（仅 POST 时有效）。
            end_date (str, optional): 结束日期（仅 POST 时有效）。

        返回:
            dict: 板块历史行情数据。
        """
        if code:
            return self._base.get(f"{self._PREFIX}/findHistory/{code}")

        body = {
            "pageNum": page_num,
            "pageSize": page_size,
            "startDate": start_date,
            "endDate": end_date,
        }
        return self._base.post(f"{self._PREFIX}/findHistory", json_body=body)

    # -------------------------------------------------------------------------
    # 板块关联 & 内部个股
    # -------------------------------------------------------------------------

    def find_relation_stock(self, code: str) -> Dict[str, Any]:
        """
        查询指定板块关联的全部股票代码。

        对应 Java 端: ``findRelationStock(@PathVariable String code)``

        请求方式: GET ``/pythonBk/findRelationStock/{code}``

        参数:
            code (str): 板块代码，如 ``880952``。

        返回:
            dict: 股票代码字符串列表。
        """
        return self._base.get(f"{self._PREFIX}/findRelationStock/{code}")

    def find_stock_up_history(self, code: str, curr_date: str) -> Dict[str, Any]:
        """
        查询指定板块在某日期内的个股历史行情。

        对应 Java 端: ``findStockUpHistory(@PathVariable String code, @PathVariable String currDate)``

        请求方式: GET ``/pythonBk/findStockUpHistory/{code}/{currDate}``

        参数:
            code (str): 板块代码。
            curr_date (str): 日期字符串。

        返回:
            dict: 板块内个股历史行情列表。
        """
        return self._base.get(f"{self._PREFIX}/findStockUpHistory/{code}/{curr_date}")

    # -------------------------------------------------------------------------
    # 周线 / 月线
    # -------------------------------------------------------------------------

    def get_last_week_history(self, code: str, count: int) -> Dict[str, Any]:
        """
        获取板块最近 N 条周线数据。

        对应 Java 端: ``getLastWeekHistory(@PathVariable String code, @PathVariable Integer count)``

        请求方式: GET ``/pythonBk/getLastWeekHistory/{code}/{count}``

        参数:
            code (str): 板块代码。
            count (int): 查询条数。

        返回:
            dict: 板块周线数据列表。
        """
        return self._base.get(f"{self._PREFIX}/getLastWeekHistory/{code}/{count}")

    def get_last_month_history(self, code: str, count: int) -> Dict[str, Any]:
        """
        获取板块最近 N 条月线数据。

        对应 Java 端: ``getLastMonthHistory(@PathVariable String code, @PathVariable Integer count)``

        请求方式: GET ``/pythonBk/getLastMonthHistory/{code}/{count}``

        参数:
            code (str): 板块代码。
            count (int): 查询条数。

        返回:
            dict: 板块月线数据列表。
        """
        return self._base.get(f"{self._PREFIX}/getLastMonthHistory/{code}/{count}")
