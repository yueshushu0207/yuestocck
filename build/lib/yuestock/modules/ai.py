"""
yuestock.modules.ai — AI 智能分析模块
======================================

对应 Java 后端: ``PythonAiController``
请求前缀: ``/pythonAi``

本模块提供基于 AI 的股票分析接口，包括:
    - 股票走势预测
    - 个股数据库详情
    - K 线状态分析
    - 预测点位数据
    - AI 对话问答（接入大模型）

接口统计:
    - GET  接口: 4 个
    - POST 接口: 1 个
"""

from __future__ import annotations

from typing import Any, Dict, Optional

from yuestock.base import _BaseClient


class AiModule:
    """
    AI 智能分析模块。

    封装 ``/pythonAi`` 前缀下的全部 REST 接口。

    使用方式:
        >>> from yuestock import StockClient
        >>> client = StockClient(token="xxx")
        >>>
        >>> # AI 预测某股票走势
        >>> prediction = client.ai.find_prediction(code="000001")
        >>>
        >>> # K 线状态分析
        >>> state = client.ai.kline_state(code="000001")
        >>>
        >>> # AI 对话
        >>> reply = client.ai.ask(question="分析一下茅台的走势")
    """

    _PREFIX: str = "pythonAi"

    def __init__(self, base: _BaseClient) -> None:
        self._base: _BaseClient = base

    # -------------------------------------------------------------------------
    # 预测 & 分析
    # -------------------------------------------------------------------------

    def find_prediction(
        self,
        code: str,
        curr_date: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        获取 AI 对指定股票的走势预测。

        对应 Java 端: ``findPrediction(@RequestParam String code, @RequestParam(defaultValue="") String currDate)``

        请求方式: GET ``/pythonAi/findPrediction``

        参数:
            code (str): 股票代码。
            curr_date (str, optional): 指定日期。不传则使用最新数据做预测。

        返回:
            dict: AI 预测结果，通常包含:
                - 预测涨跌概率
                - 预测目标价区间
                - 关键支撑/压力位
                - 预测依据摘要

        示例:
            >>> result = client.ai.find_prediction("000001")
            >>> result = client.ai.find_prediction("000001", curr_date="2024-01-15")
        """
        params = {"code": code}
        if curr_date is not None:
            params["currDate"] = curr_date
        return self._base.get(f"{self._PREFIX}/findPrediction", params=params)

    def find_my_db_detail(
        self,
        code: str,
        curr_date: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        获取指定股票在 AI 数据库中的详细画像。

        对应 Java 端: ``findMyDbDetail(@RequestParam String code, @RequestParam(defaultValue="") String currDate)``

        请求方式: GET ``/pythonAi/findMyDbDetail``

        参数:
            code (str): 股票代码。
            curr_date (str, optional): 指定日期。

        返回:
            dict: 股票详细画像数据，可能包含:
                - 基本面评分
                - 技术面评分
                - 资金面评分
                - 综合评级
        """
        params = {"code": code}
        if curr_date is not None:
            params["currDate"] = curr_date
        return self._base.get(f"{self._PREFIX}/findMyDbDetail", params=params)

    def kline_state(
        self,
        code: str,
        curr_date: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        获取指定股票的 K 线形态状态分析。

        对应 Java 端: ``klineState(@RequestParam String code, @RequestParam(defaultValue="") String currDate)``

        请求方式: GET ``/pythonAi/klineState``

        参数:
            code (str): 股票代码。
            curr_date (str, optional): 指定日期。

        返回:
            dict: K 线形态分析结果，通常包含:
                - 当前形态识别（如 ``头肩顶``、``W底``、``三角形整理`` 等）
                - 形态置信度
                - 后续走势概率分布
                - 关键价位提示
        """
        params = {"code": code}
        if curr_date is not None:
            params["currDate"] = curr_date
        return self._base.get(f"{self._PREFIX}/klineState", params=params)

    def predict_point_data(self) -> Dict[str, Any]:
        """
        获取 AI 预测点位数据（全局）。

        对应 Java 端: ``predictPointData()``

        请求方式: GET ``/pythonAi/predictPointData``

        返回:
            dict: 全局预测点位数据，具体结构以服务端返回为准。
        """
        return self._base.get(f"{self._PREFIX}/predictPointData")

    # -------------------------------------------------------------------------
    # AI 对话
    # -------------------------------------------------------------------------

    def ask(
        self,
        question: str,
        context: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        向 AI 助手提问。

        对应 Java 端: ``ask(@RequestBody ChatRo chatRo)``

        请求方式: POST ``/pythonAi/ask``

        参数:
            question (str): 用户问题，如 ``分析一下茅台的走势``。
            context (str, optional): 附加上下文信息。

        返回:
            dict: AI 回复内容，通常包含:
                - answer（回答文本）
                - 相关股票推荐
                - 风险提示

        示例:
            >>> reply = client.ai.ask("贵州茅台还能买吗？")
            >>> reply = client.ai.ask("推荐几只科技股", context="偏好短线")
        """
        body = {"question": question}
        if context is not None:
            body["context"] = context
        return self._base.post(f"{self._PREFIX}/ask", json_body=body)
