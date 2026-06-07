"""
yuestock.modules.stock — 股票基础信息模块
===========================================

对应 Java 后端: ``PythonStockController``
请求前缀: ``/pythonStock``

本模块提供股票基础信息的查询接口，包括:
    - 股票列表（分页）
    - 股票搜索（按代码/名称模糊查询）
    - 板块归属查询
    - 板块历史行情
    - 融资融券标的查询
    - ST/星ST 股票列表
    - 实时行情快照
    - K 线数据（后端渲染为图片或 JSON）
    - 按代码+日期查询个股详情

接口统计:
    - GET  接口: 10 个
    - POST 接口: 2 个
"""

from __future__ import annotations

from typing import Any, Dict, Optional

from yuestock.base import _BaseClient


class StockModule:
    """
    股票基础信息模块。

    封装 ``/pythonStock`` 前缀下的全部 REST 接口。

    使用方式:
        >>> from yuestock import StockClient
        >>> client = StockClient(token="xxx")
        >>>
        >>> # 搜索股票
        >>> stocks = client.stock.find_by_code(keyword="茅台")
        >>>
        >>> # 获取实时行情
        >>> info = client.stock.get_stock_now_info("000001")
        >>>
        >>> # 获取 K 线
        >>> kline = client.stock.get_stock_kline(code="000001", start_date="20240101")
    """

    _PREFIX: str = "pythonStock"

    def __init__(self, base: _BaseClient) -> None:
        self._base: _BaseClient = base

    # -------------------------------------------------------------------------
    # 股票列表 & 搜索
    # -------------------------------------------------------------------------

    def list_all(
        self,
        page_num: int = 1,
        page_size: int = 20,
    ) -> Dict[str, Any]:
        """
        获取全部股票列表（分页）。

        对应 Java 端: ``listAll()``（无参 POST，实际支持分页参数）

        请求方式: POST ``/pythonStock/listAll``

        参数:
            page_num (int): 页码，默认 1。
            page_size (int): 每页条数，默认 20。

        返回:
            dict: 分页股票列表，每条记录通常包含:
                - code（代码）、name（名称）
                - exchange（交易所）
                - 其他基础属性
        """
        return self._base.post(
            f"{self._PREFIX}/listAll",
            json_body={"pageNum": page_num, "pageSize": page_size},
        )

    def find_by_code(self, keyword: str) -> Dict[str, Any]:
        """
        按代码或名称模糊搜索股票。

        对应 Java 端: ``findByCode(@RequestParam String keyword)``

        请求方式: GET ``/pythonStock/findByCode``

        参数:
            keyword (str): 搜索关键词，支持:
                - 股票代码前缀（如 ``000``）
                - 股票名称关键词（如 ``茅台``）

        返回:
            dict: 匹配的股票列表。

        示例:
            >>> result = client.stock.find_by_code("000001")
            >>> result = client.stock.find_by_code("茅台")
        """
        return self._base.get(f"{self._PREFIX}/findByCode", params={"keyword": keyword})

    # -------------------------------------------------------------------------
    # 板块归属 & 板块历史
    # -------------------------------------------------------------------------

    def get_bk_list(self, code: str) -> Dict[str, Any]:
        """
        查询指定股票所属的板块列表。

        对应 Java 端: ``getBkList(CodeRo codeRo)``

        请求方式: GET ``/pythonStock/getBkList``

        参数:
            code (str): 股票代码。

        返回:
            dict: 板块归属列表，每条包含:
                - 板块代码、板块名称
                - 板块类型（行业/概念/地域）
        """
        return self._base.get(f"{self._PREFIX}/getBkList", params={"code": code})

    def get_bk_history_list(self, code: str) -> Dict[str, Any]:
        """
        查询指定股票的板块历史行情。

        对应 Java 端: ``getBkHistoryList(CodeRo codeRo)``

        请求方式: GET ``/pythonStock/getBkHistoryList``

        参数:
            code (str): 股票代码。

        返回:
            dict: 该股票所属各板块的历史行情数据。
        """
        return self._base.get(f"{self._PREFIX}/getBkHistoryList", params={"code": code})

    # -------------------------------------------------------------------------
    # 融资融券 & ST 相关
    # -------------------------------------------------------------------------

    def find_no_can_rong(self) -> Dict[str, Any]:
        """
        获取不可融资融券的股票列表。

        对应 Java 端: ``findNoCanRong()``

        请求方式: GET ``/pythonStock/findNoCanRong``

        返回:
            dict: 不可融资融券股票代码映射，通常格式为 ``{code: name}``。
        """
        return self._base.get(f"{self._PREFIX}/findNoCanRong")

    def find_can_rong(self) -> Dict[str, Any]:
        """
        获取可融资融券的股票列表。

        对应 Java 端: ``findCanRong()``

        请求方式: GET ``/pythonStock/findCanRong``

        返回:
            dict: 可融资融券股票代码映射，通常格式为 ``{code: name}``。
        """
        return self._base.get(f"{self._PREFIX}/findCanRong")

    def get_star_st_list(self) -> Dict[str, Any]:
        """
        获取 *ST 股票列表（退市风险警示）。

        对应 Java 端: ``getStarStList()``

        请求方式: GET ``/pythonStock/getStarStList``

        返回:
            dict: *ST 股票代码列表。
        """
        return self._base.get(f"{self._PREFIX}/getStarStList")

    def get_st_list(self) -> Dict[str, Any]:
        """
        获取 ST 股票列表（其他风险警示）。

        对应 Java 端: ``getStList()``

        请求方式: GET ``/pythonStock/getStList``

        返回:
            dict: ST 股票代码列表。
        """
        return self._base.get(f"{self._PREFIX}/getStList")

    # -------------------------------------------------------------------------
    # 实时行情 & K 线
    # -------------------------------------------------------------------------

    def get_stock_now_info(self, code: str) -> Dict[str, Any]:
        """
        获取指定股票的实时行情快照。

        对应 Java 端: ``getStockNowInfo(@PathVariable String code)``

        请求方式: GET ``/pythonStock/getStockNowInfo/{code}``

        参数:
            code (str): 股票代码。

        返回:
            dict: 实时行情数据，通常包含:
                - 最新价、涨跌幅、涨跌额
                - 开盘价、最高价、最低价、昨收
                - 成交量、成交额
                - 市盈率、市值等扩展字段
        """
        return self._base.get(f"{self._PREFIX}/getStockNowInfo/{code}")

    def get_stock_kline(
        self,
        code: str,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        kline_type: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        获取指定股票的 K 线数据。

        对应 Java 端: ``getStockKline(@RequestBody BasicCodeRo basicCodeRo)``

        请求方式: POST ``/pythonStock/getStockKline``

        参数:
            code (str): 股票代码，**必填**。
            start_date (str, optional): 开始日期（格式 ``YYYYMMDD`` 或 ``YYYY-MM-DD``）。
            end_date (str, optional): 结束日期。
            kline_type (str, optional): K 线类型，如 ``day``、``week``、``month`` 等。

        返回:
            dict: K 线数据。注意服务端可能返回图片 URL 或 JSON 数据，
            具体以实际返回为准。
        """
        body = {
            "code": code,
            "startDate": start_date,
            "endDate": end_date,
            "klineType": kline_type,
        }
        return self._base.post(f"{self._PREFIX}/getStockKline", json_body=body)

    # -------------------------------------------------------------------------
    # 单股详情查询
    # -------------------------------------------------------------------------

    def get_by_code(self, code: str) -> Dict[str, Any]:
        """
        按代码获取单只股票的基础信息。

        对应 Java 端: ``getByCode(@PathVariable String code)``

        请求方式: GET ``/pythonStock/getByCode/{code}``

        参数:
            code (str): 股票代码。

        返回:
            dict: 股票基础信息。
        """
        return self._base.get(f"{self._PREFIX}/getByCode/{code}")

    def get_by_code_and_date(self, code: str, date: str) -> Dict[str, Any]:
        """
        按代码+日期获取股票的详细历史数据。

        对应 Java 端: ``getByCodeAndDate(@PathVariable String code, @PathVariable String date)``

        请求方式: GET ``/pythonStock/getByCodeAndDate/{code}/{date}``

        参数:
            code (str): 股票代码。
            date (str): 日期字符串。

        返回:
            dict: 指定日期的股票详细数据。
        """
        return self._base.get(f"{self._PREFIX}/getByCodeAndDate/{code}/{date}")
