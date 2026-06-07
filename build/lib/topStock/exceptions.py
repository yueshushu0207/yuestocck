"""
topStock.exceptions — 自定义异常模块
=====================================

定义 SDK 中所有可能抛出的自定义异常，便于调用方精准捕获和处理错误。

异常继承链:
    Exception
    └── TopStockError          (SDK 根异常)
        ├── AuthenticationError (鉴权失败)
        ├── RequestError        (网络/HTTP 请求异常)
        └── ApiError            (服务端业务异常)

使用示例:
    from topStock import StockClient
    from topStock.exceptions import AuthenticationError, ApiError

    try:
        client = StockClient(token="invalid_token")
        client.trade.deal()
    except AuthenticationError as e:
        print(f"Token 无效: {e}")
    except ApiError as e:
        print(f"API 返回错误: {e.code} - {e.message}")
"""


# =============================================================================
# 根异常类
# =============================================================================
class TopStockError(Exception):
    """
    topStock SDK 所有异常的基类。

    捕获此异常可处理所有由本 SDK 抛出的错误。
    建议调用方在无法确定具体异常类型时捕获此类。

    属性:
        message (str): 错误描述信息
    """

    def __init__(self, message: str = "topStock SDK 发生未知错误") -> None:
        super().__init__(message)
        self.message = message

    def __str__(self) -> str:
        return f"[{self.__class__.__name__}] {self.message}"


# =============================================================================
# 鉴权异常
# =============================================================================
class AuthenticationError(TopStockError):
    """
    鉴权失败异常。

    触发场景:
        - 实例化 StockClient 时传入空 token
        - 服务端返回 401 Unauthorized（Token 无效或过期）

    建议处理:
        检查 token 是否正确，或联系管理员重新获取有效 token。

    示例:
        raise AuthenticationError("Token 不能为空")
    """

    def __init__(self, message: str = "Authorization Token 无效或缺失") -> None:
        super().__init__(message)


# =============================================================================
# 网络/请求异常
# =============================================================================
class RequestError(TopStockError):
    """
    HTTP 请求异常。

    触发场景:
        - 网络连接超时（connect timeout / read timeout）
        - DNS 解析失败
        - 服务端无响应
        - requests 库底层抛出的 ConnectionError、Timeout 等

    属性:
        original_error (Exception): 原始的 requests 异常对象（如有）

    建议处理:
        检查网络连通性，或稍后重试。

    示例:
        try:
            requests.get(url, timeout=5)
        except requests.Timeout as e:
            raise RequestError(f"请求超时: {e}") from e
    """

    def __init__(
        self,
        message: str = "HTTP 请求发生异常",
        original_error: Exception = None,
    ) -> None:
        super().__init__(message)
        self.original_error = original_error


# =============================================================================
# API 业务异常
# =============================================================================
class ApiError(TopStockError):
    """
    服务端业务异常。

    触发场景:
        - HTTP 状态码 >= 400（如 400 Bad Request、500 Internal Server Error）
        - 服务端返回的 JSON 中 success 字段为 False
        - 请求参数校验失败

    属性:
        status_code (int): HTTP 状态码
        code (str): 服务端业务错误码（如有）
        response_body (dict): 服务端返回的完整响应体

    建议处理:
        根据 code 或 status_code 做针对性处理，或记录日志后告警。

    示例:
        raise ApiError(
            message="股票代码不存在",
            status_code=400,
            code="STOCK_NOT_FOUND",
            response_body={"success": False, "msg": "股票代码不存在"}
        )
    """

    def __init__(
        self,
        message: str = "API 调用失败",
        status_code: int = None,
        code: str = None,
        response_body: dict = None,
    ) -> None:
        super().__init__(message)
        self.status_code = status_code
        self.code = code
        self.response_body = response_body or {}

    def __str__(self) -> str:
        parts = [f"[{self.__class__.__name__}]"]
        if self.status_code is not None:
            parts.append(f"HTTP {self.status_code}")
        if self.code:
            parts.append(f"Code={self.code}")
        parts.append(self.message)
        return " ".join(parts)
