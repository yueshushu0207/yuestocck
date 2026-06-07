"""
topStock — yueStock 股票数据 SDK 顶层入口模块
=====================================================

本模块作为 yueStock 包的统一入口，对外暴露唯一的 `StockClient` 类。
用户通过实例化 `StockClient` 即可访问后端所有 62 个 REST API 接口。

快速开始:
    >>> from topStock import StockClient
    >>> client = StockClient(token="your_api_token")
    >>> result = client.trade.deal()
    >>> print(result)

模块结构说明:
    - StockClient    : 核心客户端类，持有所有业务模块实例
    - trade          : 股票交易相关接口（持仓、资金、成交记录等）
    - strategy       : 策略选股相关接口
    - stock_history  : 股票历史行情数据（日线/周线/月线/分钟线）
    - extend         : 扩展数据（龙虎榜、资金流入、同花顺新闻、公告等）
    - stock          : 股票基础信息（列表、搜索、板块归属、K线、实时行情等）
    - bk             : 板块/概念/地域行情数据
    - pool           : 股票池相关数据（涨停池、异动池、龙虎榜池）
    - ai             : AI 智能分析接口（预测、K线状态、对话问答等）
    - holiday        : 交易日历、节假日查询

异常体系:
    - AuthenticationError : Token 无效或缺失
    - RequestError        : HTTP 请求异常（超时、连接失败等）
    - ApiError            : 服务端返回非成功状态码
"""

# =============================================================================
# 统一对外暴露的符号
# =============================================================================
from topStock.client import StockClient          # 核心客户端类
from topStock.exceptions import (                 # 异常类（按需导入）
    AuthenticationError,
    RequestError,
    ApiError,
)

# 版本号（遵循 PEP 440）
__version__ = "1.0.0"

# 包元数据
__author__ = "岳泽霖"
__all__ = [
    # 核心类
    "StockClient",
    # 异常类
    "AuthenticationError",
    "RequestError",
    "ApiError",
    # 版本号
    "__version__",
]
