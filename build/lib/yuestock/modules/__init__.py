"""
yuestock.modules — 业务模块子包
================================

本包包含 9 个业务领域模块，分别对应 Java 后端 9 个 Controller:
    - trade          → PythonTradeController      (/pythonTrade)
    - strategy       → PythonStrategyController   (/pythonStrategy)
    - stock_history  → PythonStockHistoryController (/pythonStockHistory)
    - extend         → PythonExtendController     (/pythonExtend)
    - stock          → PythonStockController      (/pythonStock)
    - bk             → PythonBkController         (/pythonBk)
    - pool           → PythonPoolController       (/pythonPool)
    - ai             → PythonAiController         (/pythonAi)
    - holiday        → PythonHolidayController    (/pythonHoliday)

每个模块类接收一个 `_BaseClient` 实例，通过 `_base.get()` / `_base.post()`
发起 HTTP 请求，将 Java 端的 REST 接口映射为 Python 方法。
"""

# 空文件，仅用于标记目录为 Python 包
