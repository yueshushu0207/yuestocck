"""
yuestock.modules.extend — 扩展数据模块
=======================================

对应 Java 后端: ``PythonExtendController``
请求前缀: ``/pythonExtend``

本模块提供各类扩展市场数据，包括:
    - 同花顺行情历史（listToday）
    - 当前行情快照（getNow）
    - 龙虎榜数据（topList / topNowDay / topYesDay）
    - 资金流向数据（moneyList / moneyNowDay / moneyYesDay）
    - 公告查询（gongGaoByCode）
    - 同花顺新闻（thsNewsList）

接口统计:
    - GET  接口: 2 个
    - POST 接口: 8 个
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from yuestock.base import _BaseClient


class ExtendModule:
    """
    扩展数据模块。

    封装 ``/pythonExtend`` 前缀下的全部 REST 接口。

    使用方式:
        >>> from yuestock import StockClient
        >>> client = StockClient(token="xxx")
        >>>
        >>> # 获取当日龙虎榜
        >>> lhb = client.extend.top_now_day()
        >>>
        >>> # 获取某股票资金流向
        >>> money = client.extend.money_list(code="000001")
        >>>
        >>> # 获取公告
        >>> gg = client.extend.gong_gao_by_code("000001")
    """

    _PREFIX: str = "pythonExtend"

    def __init__(self, base: _BaseClient) -> None:
        self._base: _BaseClient = base

    # -------------------------------------------------------------------------
    # 同花顺行情
    # -------------------------------------------------------------------------

    def list_today(
        self,
        page_num: int = 1,
        page_size: int = 20,
        code: Optional[str] = None,
        date: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        查询同花顺行情历史数据（分页）。

        对应 Java 端: ``listToday(@RequestBody PageBasicCodeDateRo pageBasicCodeDateRo)``

        请求方式: POST ``/pythonExtend/listToday``

        参数:
            page_num (int): 页码，默认 1。
            page_size (int): 每页条数，默认 20。
            code (str, optional): 股票代码。
            date (str, optional): 日期。

        返回:
            dict: 分页行情数据。
        """
        body = {
            "pageNum": page_num,
            "pageSize": page_size,
            "code": code,
            "date": date,
        }
        return self._base.post(f"{self._PREFIX}/listToday", json_body=body)

    def get_now(self) -> Dict[str, Any]:
        """
        获取当前行情快照。

        对应 Java 端: ``getNow()``

        请求方式: GET ``/pythonExtend/getNow``

        返回:
            dict: 当前市场行情快照。
        """
        return self._base.get(f"{self._PREFIX}/getNow")

    # -------------------------------------------------------------------------
    # 龙虎榜
    # -------------------------------------------------------------------------

    def top_list(self, code: str) -> Dict[str, Any]:
        """
        获取指定股票的龙虎榜历史数据。

        对应 Java 端: ``topList(@RequestBody CodeRo codeRo)``

        请求方式: POST ``/pythonExtend/topList``

        参数:
            code (str): 股票代码。

        返回:
            dict: 龙虎榜数据列表。
        """
        return self._base.post(f"{self._PREFIX}/topList", json_body={"code": code})

    def top_now_day(self) -> Dict[str, Any]:
        """
        获取当日龙虎榜数据。

        对应 Java 端: ``topNowDay()``

        请求方式: POST ``/pythonExtend/topNowDay``

        返回:
            dict: 当日全部龙虎榜记录。
        """
        return self._base.post(f"{self._PREFIX}/topNowDay")

    def top_yes_day(self) -> Dict[str, Any]:
        """
        获取昨日龙虎榜数据。

        对应 Java 端: ``topYesDay()``

        请求方式: POST ``/pythonExtend/topYesDay``

        返回:
            dict: 昨日全部龙虎榜记录。
        """
        return self._base.post(f"{self._PREFIX}/topYesDay")

    # -------------------------------------------------------------------------
    # 资金流向
    # -------------------------------------------------------------------------

    def money_list(self, code: str) -> Dict[str, Any]:
        """
        获取指定股票的资金流向历史。

        对应 Java 端: ``moneyList(@RequestBody CodeRo codeRo)``

        请求方式: POST ``/pythonExtend/moneyList``

        参数:
            code (str): 股票代码。

        返回:
            dict: 资金流向数据列表，通常包含:
                - 主力净流入/流出
                - 散户净流入/流出
                - 大单/中单/小单分布
        """
        return self._base.post(f"{self._PREFIX}/moneyList", json_body={"code": code})

    def money_now_day(self) -> Dict[str, Any]:
        """
        获取当日全部股票资金流向。

        对应 Java 端: ``moneyNowDay()``

        请求方式: POST ``/pythonExtend/moneyNowDay``

        返回:
            dict: 当日资金流向汇总。
        """
        return self._base.post(f"{self._PREFIX}/moneyNowDay")

    def money_yes_day(self) -> Dict[str, Any]:
        """
        获取昨日全部股票资金流向。

        对应 Java 端: ``moneyYesDay()``

        请求方式: POST ``/pythonExtend/moneyYesDay``

        返回:
            dict: 昨日资金流向汇总。
        """
        return self._base.post(f"{self._PREFIX}/moneyYesDay")

    # -------------------------------------------------------------------------
    # 公告 & 新闻
    # -------------------------------------------------------------------------

    def gong_gao_by_code(self, code: str) -> Dict[str, Any]:
        """
        查询指定股票的公告列表。

        对应 Java 端: ``gongGaoByCode(String code)``

        请求方式: GET ``/pythonExtend/gongGaoByCode``

        参数:
            code (str): 股票代码。

        返回:
            dict: 公告列表，每条通常包含:
                - 标题、发布时间
                - 公告类型、PDF 链接
        """
        return self._base.get(f"{self._PREFIX}/gongGaoByCode", params={"code": code})

    def ths_news_list(self) -> Dict[str, Any]:
        """
        获取同花顺新闻列表。

        对应 Java 端: ``thsNewsList()``

        请求方式: POST ``/pythonExtend/thsNewsList``

        返回:
            dict: 新闻列表，每条通常包含:
                - 标题、摘要、发布时间、来源
        """
        return self._base.post(f"{self._PREFIX}/thsNewsList")
