"""
yuestock.client — 核心 HTTP 客户端模块
=======================================

本模块包含 `StockClient` 类，作为 SDK 的唯一入口，统一管理:
    - Base URL 拼接
    - Authorization Token 注入请求头
    - GET / POST 请求的封装与异常转换
    - 各业务子模块的实例挂载

设计思路:
    - 采用 "组合" 模式：StockClient 本身不直接实现业务接口，
      而是持有 9 个业务模块实例（trade/stock/bk/...），
      通过属性访问器暴露给外部。
    - 所有业务模块共享同一个 `_BaseClient` 实例，
      确保 session、headers、超时配置一致。
    - 使用 requests.Session 复用 TCP 连接，提升高频调用性能。

线程安全:
    - requests.Session 在 CPython 下对同一 session 的并发调用
      需由调用方保证线程安全（或使用线程本地存储）。
    - 如需多线程高频调用，建议每个线程独立实例化 StockClient。

使用示例:
    >>> from yuestock import StockClient
    >>> client = StockClient(
    ...     token="your_api_token",
    ...     base_url="https://www.yueshushu.top/StockApi/",
    ...     timeout=30
    ... )
    >>> # 访问交易模块
    >>> client.trade.deal()
    >>> # 访问股票历史模块
    >>> client.stock_history.get_close_price("000001")
"""

from __future__ import annotations

from typing import Any, Dict, Optional

from yuestock.base import _BaseClient
from yuestock.exceptions import ApiError, AuthenticationError, RequestError
from yuestock.modules.ai import AiModule
from yuestock.modules.bk import BkModule
from yuestock.modules.extend import ExtendModule
from yuestock.modules.holiday import HolidayModule
from yuestock.modules.pool import PoolModule
from yuestock.modules.stock import StockModule
from yuestock.modules.stock_history import StockHistoryModule
from yuestock.modules.strategy import StrategyModule
from yuestock.modules.trade import TradeModule

# =============================================================================
# 常量配置
# =============================================================================
DEFAULT_BASE_URL: str = "https://www.yueshushu.top/StockApi/"
"""默认 API 基础地址，以斜杠结尾，便于路径拼接。"""

DEFAULT_TIMEOUT: int = 30
"""默认请求超时时间（秒），覆盖连接和读取两个阶段。"""

DEFAULT_RETRIES: int = 0
"""默认重试次数（暂不使用，预留扩展）。"""


# =============================================================================
# 对外暴露的核心客户端
# =============================================================================
class StockClient:
    """
    yuestock SDK 的核心客户端，**唯一对外入口**。

    初始化后，通过属性访问各业务模块，每个模块提供一组领域接口。

    属性一览:
        - trade          : 股票交易（持仓、资金、成交）
        - strategy       : 策略选股
        - stock_history  : 历史行情（日/周/月/分钟线）
        - extend         : 扩展数据（龙虎榜、资金流向、新闻公告）
        - stock          : 股票基础信息（搜索、K线、实时行情）
        - bk             : 板块/概念/地域
        - pool           : 股票池（涨停池、异动池）
        - ai             : AI 分析（预测、K线状态、问答）
        - holiday        : 交易日历

    使用示例:
        >>> client = StockClient(token="your_token_here")
        >>>
        >>> # 1. 获取当前成交记录
        >>> deals = client.trade.deal()
        >>>
        >>> # 2. 搜索股票
        >>> stocks = client.stock.find_by_code(keyword="贵州茅台")
        >>>
        >>> # 3. 获取板块列表
        >>> bks = client.bk.list_bk()
        >>>
        >>> # 4. 获取历史 K 线
        >>> kline = client.stock.get_stock_kline(code="000001", start_date="20240101")
        >>>
        >>> # 5. 查询 AI 预测
        >>> prediction = client.ai.find_prediction(code="000001")
    """

    def __init__(
        self,
        token: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: int = DEFAULT_TIMEOUT,
    ) -> None:
        """
        初始化 StockClient。

        参数:
            token (str): API 鉴权 Token，**必填**。可从管理后台获取。
            base_url (str, optional): API 基础地址，默认官方地址。
            timeout (int, optional): 请求超时秒数，默认 30。

        示例:
            >>> client = StockClient(token="Bearer xxx.yyy.zzz")
            >>> client = StockClient(
            ...     token="my_token",
            ...     base_url="https://www.yueshushu.top/StockApi/",
            ...     timeout=60
            ... )
        """
        # 创建底层 HTTP 客户端
        self._base: _BaseClient = _BaseClient(
            token=token,
            base_url=base_url,
            timeout=timeout,
        )

        # ----------------------------------------------------------------------
        # 挂载所有业务模块
        # 每个模块接收 _base 实例，通过它发起 HTTP 请求
        # ----------------------------------------------------------------------
        self._trade: TradeModule = TradeModule(self._base)
        self._strategy: StrategyModule = StrategyModule(self._base)
        self._stock_history: StockHistoryModule = StockHistoryModule(self._base)
        self._extend: ExtendModule = ExtendModule(self._base)
        self._stock: StockModule = StockModule(self._base)
        self._bk: BkModule = BkModule(self._base)
        self._pool: PoolModule = PoolModule(self._base)
        self._ai: AiModule = AiModule(self._base)
        self._holiday: HolidayModule = HolidayModule(self._base)

    # -------------------------------------------------------------------------
    # 属性访问器：将内部模块实例暴露给外部
    # -------------------------------------------------------------------------
    @property
    def trade(self) -> TradeModule:
        """交易模块：持仓、资金、成交记录等接口。"""
        return self._trade

    @property
    def strategy(self) -> StrategyModule:
        """策略模块：策略选股相关接口。"""
        return self._strategy

    @property
    def stock_history(self) -> StockHistoryModule:
        """历史行情模块：日线/周线/月线/分钟线数据。"""
        return self._stock_history

    @property
    def extend(self) -> ExtendModule:
        """扩展数据模块：龙虎榜、资金流向、新闻、公告等。"""
        return self._extend

    @property
    def stock(self) -> StockModule:
        """股票基础模块：股票列表、搜索、K线、实时行情等。"""
        return self._stock

    @property
    def bk(self) -> BkModule:
        """板块模块：板块/概念/地域行情数据。"""
        return self._bk

    @property
    def pool(self) -> PoolModule:
        """股票池模块：涨停池、异动池、龙虎榜池。"""
        return self._pool

    @property
    def ai(self) -> AiModule:
        """AI 分析模块：预测、K线状态、智能问答。"""
        return self._ai

    @property
    def holiday(self) -> HolidayModule:
        """节假日模块：交易日历、前后交易日查询。"""
        return self._holiday
