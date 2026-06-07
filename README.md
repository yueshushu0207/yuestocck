# yuestock — 岳叔叔股票数据 Python SDK

> **PyPI 包名**: `yuestock`  
> **Python 模块名**: `yuestock`  
> **版本**: 1.0.0  
> **Python 版本要求**: >= 3.8  
> **作者**: 岳泽霖  
> **项目主页**: https://www.yueshushu.top/Stock

---

## 目录

1. [项目简介](#1-项目简介)
2. [安装](#2-安装)
3. [快速开始](#3-快速开始)
4. [核心概念](#4-核心概念)
5. [完整 API 手册](#5-完整-api-手册)
   - [5.1 交易模块 (trade)](#51-交易模块-trade)
   - [5.2 策略模块 (strategy)](#52-策略模块-strategy)
   - [5.3 历史行情模块 (stock_history)](#53-历史行情模块-stock_history)
   - [5.4 扩展数据模块 (extend)](#54-扩展数据模块-extend)
   - [5.5 股票基础模块 (stock)](#55-股票基础模块-stock)
   - [5.6 板块模块 (bk)](#56-板块模块-bk)
   - [5.7 股票池模块 (pool)](#57-股票池模块-pool)
   - [5.8 AI 模块 (ai)](#58-ai-模块-ai)
   - [5.9 节假日模块 (holiday)](#59-节假日模块-holiday)
6. [异常处理](#6-异常处理)
7. [高级用法](#7-高级用法)
8. [常见问题 (FAQ)](#8-常见问题-faq)
9. [更新日志](#9-更新日志)
10. [开源协议](#10-开源协议)

---

## 1. 项目简介

`yuestock` 是岳叔叔（yueshushu.top）股票数据平台的官方 Python SDK，将 Java 后端暴露的 **62 个 REST API** 封装为简洁的 Python 调用方式。

### 主要特性

| 特性 | 说明 |
|------|------|
| **完整覆盖** | 9 大业务模块，62 个接口，对应 Java 端 9 个 Controller |
| **统一鉴权** | 单次传入 Token，所有请求自动携带 `Authorization` 请求头 |
| **零重依赖** | 仅依赖 `requests>=2.20.0`，无其他重量级库 |
| **异常体系** | 自定义异常类，精准区分网络错误、鉴权失败、服务端错误 |
| **连接复用** | 内部使用 `requests.Session` 复用 TCP 连接，高频调用更稳定 |
| **详细注释** | 每个方法均包含完整文档字符串、参数说明、返回值示例 |

### 支持的 Python 版本

- Python 3.8
- Python 3.9
- Python 3.10
- Python 3.11
- Python 3.12
- Python 3.13

---

## 2. 安装

### 从 PyPI 安装（推荐）

```bash
pip install yuestock
```

### 从源码安装

```bash
git clone https://github.com/your-repo/yuestock.git
cd yuestock
pip install -e .
```

### 验证安装

```python
import yuestock
print(yuestock.__version__)   # 输出: 1.0.0
```

---

## 3. 快速开始

### 3.1 初始化客户端

```python
from yuestock import StockClient

# 使用默认 base_url 和超时时间  可用 stock   可以前往 https://www.yueshushu.top/Stock 注册后获取该值
client = StockClient(token="your_api_token_here")

# 或自定义配置
client = StockClient(
    token="your_api_token_here",
    base_url="https://www.yueshushu.top/StockApi/",
    timeout=60
)
```

**参数说明**:

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| `token` | `str` | 是 | — | API 鉴权 Token，从管理后台获取 |
| `base_url` | `str` | 否 | `https://www.yueshushu.top/StockApi/` | API 基础地址，**必须以 `/` 结尾** |
| `timeout` | `int` | 否 | `30` | 请求超时秒数 |

### 3.2 调用接口示例

```python
# ========== 股票搜索 ==========
result = client.stock.find_by_code(keyword="茅台")
# result = {"success": True, "data": [{"code": "600519", "name": "贵州茅台"}, ...]}

# ========== 实时行情 ==========
result = client.stock.get_stock_now_info("000001")
# result = {"success": True, "data": {"price": 10.50, "change": 0.05, ...}}

# ========== 历史日线 ==========
result = client.stock_history.get_last_history(code="000001", count=30)

# ========== 板块列表 ==========
result = client.bk.list_bk()

# ========== AI 预测 ==========
result = client.ai.find_prediction(code="000001")

# ========== 交易日查询 ==========
result = client.holiday.get_trade_day("2024-02-09")
# result = {"success": True, "data": 0}   # 0 表示非交易日，1 表示交易日
```

---

## 4. 核心概念

### 4.1 模块层级结构

```
StockClient (顶层入口)
    ├── trade          → /pythonTrade       (股票交易)
    ├── strategy       → /pythonStrategy    (策略选股)
    ├── stock_history  → /pythonStockHistory (历史行情)
    ├── extend         → /pythonExtend      (扩展数据)
    ├── stock          → /pythonStock       (股票基础信息)
    ├── bk             → /pythonBk          (板块/概念/地域)
    ├── pool           → /pythonPool        (股票池)
    ├── ai             → /pythonAi          (AI 分析)
    └── holiday        → /pythonHoliday     (交易日历)
```

### 4.2 返回值说明

**所有接口统一返回 `dict` 类型**，即服务端 JSON 响应反序列化后的 Python 字典。

标准响应结构（以服务端实际返回为准）:

```python
{
    "success": True,           # 请求是否成功
    "data": {...},             # 业务数据（类型因接口而异）
    "msg": "操作成功",         # 提示信息
    "code": "200"              # 业务状态码
}
```

### 4.3 请求方式映射

| Java 注解 | Python 调用方式 |
|-----------|----------------|
| `@GetMapping` | `client._base.get(endpoint, params={...})` |
| `@PostMapping` | `client._base.post(endpoint, json_body={...})` |
| `@PathVariable` | URL 路径参数直接拼接，如 `/pythonStockHistory/getMinuteData/{code}` |
| `@RequestParam` | 转换为 `params` 字典传递 |
| `@RequestBody` | 转换为 `json_body` 字典传递 |

---

## 5. 完整 API 手册

> 以下每个方法均列出：
> - **对应 Java 方法**: 便于追溯源码
> - **HTTP 方法 + 路径**: 便于调试抓包
> - **参数说明**: 必填/选填、类型、示例
> - **返回值说明**: 数据类型和字段含义

---

### 5.1 交易模块 (trade)

> 请求前缀: `/pythonTrade`  
> 对应 Java: `PythonTradeController`

#### `trade.deal()` → 当日成交记录

```python
result = client.trade.deal()
```

| 项目 | 说明 |
|------|------|
| Java 对应 | `PythonTradeController.deal()` |
| HTTP | `GET /pythonTrade/deal` |
| 参数 | 无 |
| 返回 | `dict` — 当日成交列表 |

#### `trade.deal_history()` → 历史成交记录

```python
result = client.trade.deal_history()
```

| 项目 | 说明 |
|------|------|
| Java 对应 | `PythonTradeController.dealHistory()` |
| HTTP | `GET /pythonTrade/dealHistory` |
| 参数 | 无 |
| 返回 | `dict` — 分页历史成交记录 |

#### `trade.money()` → 账户资金

```python
result = client.trade.money()
```

| 项目 | 说明 |
|------|------|
| Java 对应 | `PythonTradeController.money()` |
| HTTP | `GET /pythonTrade/money` |
| 参数 | 无 |
| 返回 | `dict` — 总资产、可用资金、持仓市值等 |

#### `trade.position()` → 当前持仓

```python
result = client.trade.position()
```

| 项目 | 说明 |
|------|------|
| Java 对应 | `PythonTradeController.position()` |
| HTTP | `GET /pythonTrade/position` |
| 参数 | 无 |
| 返回 | `dict` — 持仓明细（代码、名称、数量、成本、盈亏等） |

---

### 5.2 策略模块 (strategy)

> 请求前缀: `/pythonStrategy`  
> 对应 Java: `PythonStrategyController`

#### `strategy.get_choose(date)` → 策略选股结果

```python
result = client.strategy.get_choose(date="2024-01-15")
```

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `date` | `str` | 是 | 日期，格式 `YYYY-MM-DD` 或 `YYYYMMDD` |

| 项目 | 说明 |
|------|------|
| Java 对应 | `PythonStrategyController.getChoose(@PathVariable String date)` |
| HTTP | `GET /pythonStrategy/getChoose/{date}` |
| 返回 | `dict` — 当日策略选股结果列表 |

---

### 5.3 历史行情模块 (stock_history)

> 请求前缀: `/pythonStockHistory`  
> 对应 Java: `PythonStockHistoryController`

#### `stock_history.get_minute_data(code, date)` → 分钟线数据

```python
# 最新分钟线
result = client.stock_history.get_minute_data("000001")

# 指定日期分钟线
result = client.stock_history.get_minute_data("000001", date="2024-01-15")
```

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `code` | `str` | 是 | 股票代码 |
| `date` | `str` | 否 | 指定日期。不传则查最新 |

#### `stock_history.get_close_price(code)` → 收盘价序列

```python
result = client.stock_history.get_close_price("000001")
prices = result.get("data", [])   # List[float]
```

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `code` | `str` | 是 | 股票代码 |

#### `stock_history.get_all_history_by_date(date)` → 批量查询某日全部股票行情

```python
result = client.stock_history.get_all_history_by_date("2024-01-15")
```

#### `stock_history.get_last_all_history()` → 最近交易日全部股票行情

```python
result = client.stock_history.get_last_all_history()
```

#### `stock_history.get_last_history(code, end_date=..., count=...)` → 最近日线

```python
# 按数量查询最近 30 条日线
result = client.stock_history.get_last_history("000001", count=30)

# 按截止日期查询
result = client.stock_history.get_last_history("000001", end_date="2024-01-15")
```

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `code` | `str` | 是 | 股票代码 |
| `end_date` | `str` | 二选一 | 截止日期 |
| `count` | `int` | 二选一 | 查询条数 |

**注意**: `end_date` 和 `count` 只能传一个，同时传会抛出 `ValueError`。

#### `stock_history.history(...)` → 分页查询历史行情

```python
result = client.stock_history.history(
    code="000001",
    start_date="20240101",
    end_date="20240131",
    page_num=1,
    page_size=50
)
```

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| `code` | `str` | 否 | `None` | 股票代码 |
| `start_date` | `str` | 否 | `None` | 开始日期 |
| `end_date` | `str` | 否 | `None` | 结束日期 |
| `page_num` | `int` | 否 | `1` | 页码 |
| `page_size` | `int` | 否 | `20` | 每页条数 |

#### `stock_history.get_last_week_history(code, count)` → 周线数据

```python
result = client.stock_history.get_last_week_history("000001", count=10)
```

#### `stock_history.get_last_month_history(code, count)` → 月线数据

```python
result = client.stock_history.get_last_month_history("000001", count=6)
```

---

### 5.4 扩展数据模块 (extend)

> 请求前缀: `/pythonExtend`  
> 对应 Java: `PythonExtendController`

#### `extend.list_today(...)` → 同花顺行情历史（分页）

```python
result = client.extend.list_today(code="000001", page_num=1, page_size=20)
```

#### `extend.get_now()` → 当前行情快照

```python
result = client.extend.get_now()
```

#### `extend.top_list(code)` → 某股票龙虎榜历史

```python
result = client.extend.top_list("000001")
```

#### `extend.top_now_day()` → 当日龙虎榜

```python
result = client.extend.top_now_day()
```

#### `extend.top_yes_day()` → 昨日龙虎榜

```python
result = client.extend.top_yes_day()
```

#### `extend.money_list(code)` → 某股票资金流向历史

```python
result = client.extend.money_list("000001")
```

#### `extend.money_now_day()` → 当日全部资金流向

```python
result = client.extend.money_now_day()
```

#### `extend.money_yes_day()` → 昨日全部资金流向

```python
result = client.extend.money_yes_day()
```

#### `extend.gong_gao_by_code(code)` → 公告查询

```python
result = client.extend.gong_gao_by_code("000001")
```

#### `extend.ths_news_list()` → 同花顺新闻

```python
result = client.extend.ths_news_list()
```

---

### 5.5 股票基础模块 (stock)

> 请求前缀: `/pythonStock`  
> 对应 Java: `PythonStockController`

#### `stock.list_all(page_num, page_size)` → 股票列表

```python
result = client.stock.list_all(page_num=1, page_size=100)
```

#### `stock.find_by_code(keyword)` → 股票搜索

```python
# 按代码搜索
result = client.stock.find_by_code("000001")

# 按名称搜索
result = client.stock.find_by_code("茅台")

# 按前缀模糊搜索
result = client.stock.find_by_code("600")
```

#### `stock.get_bk_list(code)` → 板块归属

```python
result = client.stock.get_bk_list("000001")
```

#### `stock.get_bk_history_list(code)` → 板块历史行情

```python
result = client.stock.get_bk_history_list("000001")
```

#### `stock.find_no_can_rong()` → 不可融资融券列表

```python
result = client.stock.find_no_can_rong()
```

#### `stock.find_can_rong()` → 可融资融券列表

```python
result = client.stock.find_can_rong()
```

#### `stock.get_star_st_list()` → *ST 股票列表

```python
result = client.stock.get_star_st_list()
```

#### `stock.get_st_list()` → ST 股票列表

```python
result = client.stock.get_st_list()
```

#### `stock.get_stock_now_info(code)` → 实时行情

```python
result = client.stock.get_stock_now_info("000001")
```

#### `stock.get_stock_kline(...)` → K 线数据

```python
result = client.stock.get_stock_kline(
    code="000001",
    start_date="20240101",
    end_date="20240331",
    kline_type="day"
)
```

| 参数 | 类型 | 必填 | 默认值 | 说明 |
|------|------|------|--------|------|
| `code` | `str` | 是 | — | 股票代码 |
| `start_date` | `str` | 否 | `None` | 开始日期 |
| `end_date` | `str` | 否 | `None` | 结束日期 |
| `kline_type` | `str` | 否 | `None` | K线类型：`day`/`week`/`month` |

#### `stock.get_by_code(code)` → 单股基础信息

```python
result = client.stock.get_by_code("000001")
```

#### `stock.get_by_code_and_date(code, date)` → 代码+日期查询

```python
result = client.stock.get_by_code_and_date("000001", "2024-01-15")
```

---

### 5.6 板块模块 (bk)

> 请求前缀: `/pythonBk`  
> 对应 Java: `PythonBkController`

#### `bk.list_bk()` → 行业板块列表

```python
result = client.bk.list_bk()
```

#### `bk.list_gn()` → 概念板块列表

```python
result = client.bk.list_gn()
```

#### `bk.list_dy()` → 地域板块列表

```python
result = client.bk.list_dy()
```

#### `bk.find_history_by_code(keyword)` → 按关键词搜索板块历史

```python
result = client.bk.find_history_by_code("半导体")
```

#### `bk.find_history(code=..., page_num=..., ...)` → 板块历史行情

```python
# 按代码精确查询
result = client.bk.find_history(code="880952")

# 分页查询
result = client.bk.find_history(page_num=1, page_size=20, start_date="20240101")
```

#### `bk.find_relation_stock(code)` → 板块关联股票

```python
result = client.bk.find_relation_stock("880952")
```

#### `bk.find_stock_up_history(code, curr_date)` → 板块内个股历史

```python
result = client.bk.find_stock_up_history("880952", "2024-01-15")
```

#### `bk.get_last_week_history(code, count)` → 板块周线

```python
result = client.bk.get_last_week_history("880952", 10)
```

#### `bk.get_last_month_history(code, count)` → 板块月线

```python
result = client.bk.get_last_month_history("880952", 6)
```

---

### 5.7 股票池模块 (pool)

> 请求前缀: `/pythonPool`  
> 对应 Java: `PythonPoolController`

#### `pool.list_pool_type()` → 涨停池类型枚举

```python
result = client.pool.list_pool_type()
```

#### `pool.list_pool(...)` → 涨停池数据

```python
result = client.pool.list_pool(date="2024-01-15", page_num=1, page_size=50)
```

#### `pool.list_yd_type()` → 异动池类型枚举

```python
result = client.pool.list_yd_type()
```

#### `pool.list_yd(...)` → 异动池数据

```python
result = client.pool.list_yd(date="2024-01-15", code="000001")
```

#### `pool.list_lhb(...)` → 龙虎榜数据

```python
result = client.pool.list_lhb(date="2024-01-15", page_num=1, page_size=20)
```

---

### 5.8 AI 模块 (ai)

> 请求前缀: `/pythonAi`  
> 对应 Java: `PythonAiController`

#### `ai.find_prediction(code, curr_date)` → AI 走势预测

```python
result = client.ai.find_prediction("000001")
result = client.ai.find_prediction("000001", curr_date="2024-01-15")
```

#### `ai.find_my_db_detail(code, curr_date)` → 个股 AI 画像

```python
result = client.ai.find_my_db_detail("000001")
```

#### `ai.kline_state(code, curr_date)` → K 线形态分析

```python
result = client.ai.kline_state("000001")
```

#### `ai.predict_point_data()` → 全局预测点位

```python
result = client.ai.predict_point_data()
```

#### `ai.ask(question, context)` → AI 对话问答

```python
result = client.ai.ask("贵州茅台还能买吗？")
result = client.ai.ask("推荐几只科技股", context="偏好短线，风险承受能力高")
```

---

### 5.9 节假日模块 (holiday)

> 请求前缀: `/pythonHoliday`  
> 对应 Java: `PythonHolidayController`

#### `holiday.show_list()` → 节假日列表

```python
result = client.holiday.show_list()
```

#### `holiday.get_trade_day(day)` → 判断是否为交易日

```python
result = client.holiday.get_trade_day("2024-02-09")
# result["data"] == 1  → 是交易日
# result["data"] == 0  → 非交易日
```

#### `holiday.get_before_last_day_list(days)` → 前 N 个交易日

```python
result = client.holiday.get_before_last_day_list(5)
```

#### `holiday.get_after_last_day_list(days)` → 后 N 个交易日

```python
result = client.holiday.get_after_last_day_list(5)
```

#### `holiday.get_trade_days(start_date, end_date)` → 批量获取交易日

```python
result = client.holiday.get_trade_days("2024-01-01", "2024-01-31")
```

---

## 6. 异常处理

SDK 定义了 3 种自定义异常，均继承自 `YuestockError`:

| 异常类 | 触发场景 | 建议处理 |
|--------|----------|----------|
| `AuthenticationError` | Token 为空/无效/过期 | 检查 Token 是否正确 |
| `RequestError` | 网络超时、DNS 失败、连接断开 | 检查网络，稍后重试 |
| `ApiError` | 服务端返回非 2xx 或业务错误 | 查看错误码和响应体 |

### 6.1 捕获示例

```python
from yuestock import StockClient
from yuestock.exceptions import AuthenticationError, RequestError, ApiError

client = StockClient(token="your_token")

try:
    result = client.trade.deal()
except AuthenticationError as e:
    print(f"鉴权失败: {e.message}")
    # 重新获取 Token 或退出程序
except RequestError as e:
    print(f"网络异常: {e.message}")
    if e.original_error:
        print(f"原始异常: {e.original_error}")
except ApiError as e:
    print(f"API 错误: HTTP {e.status_code}, Code={e.code}")
    print(f"响应体: {e.response_body}")
except Exception as e:
    print(f"未知错误: {e}")
```

---

## 7. 高级用法

### 7.1 自定义超时

```python
# 单个接口自定义超时（秒）
client = StockClient(token="xxx", timeout=60)

# 如需针对某次调用单独设置，可传入 timeout 参数（需 _BaseClient 支持扩展）
```

### 7.2 调试请求

```python
import logging

# 开启 requests 的调试日志
logging.basicConfig(level=logging.DEBUG)

# 所有 HTTP 请求和响应头都会被打印到控制台
```

### 7.3 多线程使用建议

`requests.Session` 在 CPython 下**非线程安全**。如需多线程高频调用，建议:

```python
import threading

def worker(token):
    # 每个线程独立创建客户端
    client = StockClient(token=token)
    result = client.stock.get_stock_now_info("000001")
    print(result)

threads = [threading.Thread(target=worker, args=("your_token",)) for _ in range(5)]
for t in threads:
    t.start()
for t in threads:
    t.join()
```

---

## 8. 常见问题 (FAQ)

### Q1: Token 从哪里获取？

请联系岳叔叔平台管理员，在管理后台生成 API Token。

### Q2: 返回的数据中 `data` 字段是什么类型？

`data` 字段的类型因接口而异，可能是:

- `list[dict]` — 列表型数据（如股票列表、成交记录）
- `dict` — 单条对象（如资金概况、实时行情）
- `list[str]` / `list[float]` — 简单值列表（如收盘价序列）
- `int` — 数值（如是否交易日：0/1）

建议根据具体接口打印 `result.get("data")` 查看结构。

### Q3: 日期格式应该传 `YYYY-MM-DD` 还是 `YYYYMMDD`？

两者均可，服务端做了兼容处理。但建议统一使用 `YYYY-MM-DD`，可读性更好。

### Q4: 分页参数 `pageNum` 从 0 还是 1 开始？

**从 1 开始**（与 Java 后端 MyBatis 分页插件保持一致）。

### Q5: 如何升级 SDK？

```bash
pip install --upgrade yuestock
```

---

## 9. 更新日志

### v1.0.0 (2026-06-07)

- 初始版本发布
- 完整覆盖 Java 后端 9 个 Controller，共 62 个接口
- 支持 Python 3.8+
- 提供统一 Authorization Token 鉴权
- 完善的异常处理体系

---

## 10. 开源协议

本项目采用 **MIT License** 开源协议。
