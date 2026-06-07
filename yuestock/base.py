"""
yuestock.base

yuestock SDK 基础 HTTP 客户端类。

该模块定义了 _BaseClient 类，封装了统一的 HTTP 请求逻辑，
避免与 client.py 之间的循环导入问题。

设计说明:
    1. _BaseClient 负责纯 HTTP 通信（URL 拼接、Header 注入、异常处理）
    2. 使用 requests.Session 复用 TCP 连接
    3. 所有业务模块持有 _BaseClient 实例来发送请求

作者: 岳泽霖
版本: 1.0.0
"""

from __future__ import annotations

import json
from typing import Any, Dict, Optional

import requests

from yuestock.exceptions import ApiError, AuthenticationError, RequestError

# =============================================================================
# 常量配置
# =============================================================================
DEFAULT_BASE_URL: str = "https://www.yueshushu.top/StockApi/"
"""默认 API 基础地址，以斜杠结尾，便于路径拼接。"""

DEFAULT_TIMEOUT: int = 30
"""默认请求超时时间（秒），覆盖连接和读取两个阶段。"""


# =============================================================================
# 内部基类：负责纯 HTTP 通信
# =============================================================================
class _BaseClient:
    """
    底层 HTTP 客户端，封装 requests 调用细节。

    职责:
        - 拼接完整 URL
        - 注入 Authorization 请求头
        - 统一处理超时、SSL、编码
        - 将 requests 异常转换为 SDK 自定义异常
        - 解析 JSON 响应并做基础校验

    注意:
        此类为内部实现，不直接对外暴露。
        外部统一通过 StockClient 及其业务模块交互。
    """

    def __init__(
        self,
        token: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: int = DEFAULT_TIMEOUT,
    ) -> None:
        """
        初始化底层 HTTP 客户端。

        参数:
            token (str):
                API 鉴权 Token，必须非空。将被放入每个请求的
                ``Authorization`` 请求头中。
            base_url (str, optional):
                API 基础地址。默认值为 ``https://www.yueshushu.top/StockApi/``。
                若自定义，**必须以斜杠 ``/`` 结尾**，否则路径拼接会出错。
            timeout (int, optional):
                单次请求超时时间（秒），默认 30 秒。
                传递 ``None`` 表示永不超时（不推荐）。

        异常:
            AuthenticationError: token 为空字符串或 None 时抛出。
            ValueError: base_url 不以斜杠结尾时抛出。
        """
        # --- Token 校验 ---
        if not token or not isinstance(token, str) or not token.strip():
            raise AuthenticationError(
                "token 不能为空，请提供有效的 Authorization Token"
            )
        self._token: str = token.strip()

        # --- Base URL 校验与规范化 ---
        if not base_url.endswith("/"):
            raise ValueError(
                f"base_url 必须以斜杠 '/' 结尾，当前值: {base_url!r}"
            )
        self._base_url: str = base_url

        self._timeout: Optional[int] = timeout

        # --- 创建 Session 以复用连接池 ---
        self._session: requests.Session = requests.Session()
        self._session.headers.update(
            {
                "Authorization": self._token,
                "Content-Type": "application/json",
                "Accept": "application/json",
                "User-Agent": (
                    "yuestock-python-sdk/1.0.0 "
                    "(https://www.yueshushu.top/)"
                ),
            }
        )

    # -------------------------------------------------------------------------
    # 内部方法：统一处理 HTTP 请求
    # -------------------------------------------------------------------------
    def _request(
        self,
        method: str,
        endpoint: str,
        *,
        params: Optional[Dict[str, Any]] = None,
        json_body: Optional[Dict[str, Any]] = None,
        **kwargs,
    ) -> Dict[str, Any]:
        """
        发送 HTTP 请求并处理响应。

        参数:
            method (str): HTTP 方法，大写，如 ``GET``、``POST``。
            endpoint (str): API 端点路径，**不带前导斜杠**，
                如 ``pythonTrade/deal``。
            params (dict, optional): URL 查询参数（用于 GET）。
            json_body (dict, optional): JSON 请求体（用于 POST）。
            **kwargs: 额外传递给 ``requests.request`` 的参数。

        返回:
            dict: 服务端返回的 JSON 反序列化后的字典。

        异常:
            RequestError: 网络层异常（超时、DNS 失败、连接断开等）。
            ApiError: 服务端返回非 2xx 状态码，或 JSON 解析失败。
        """
        url = f"{self._base_url}{endpoint}"

        # 过滤掉值为 None 的参数，避免污染 URL 或 JSON
        if params is not None:
            params = {k: v for k, v in params.items() if v is not None}
        if json_body is not None:
            json_body = {k: v for k, v in json_body.items() if v is not None}

        try:
            response = self._session.request(
                method=method.upper(),
                url=url,
                params=params,
                json=json_body,
                timeout=self._timeout,
                **kwargs,
            )
        except requests.Timeout as exc:
            raise RequestError(
                f"请求超时（{self._timeout}秒）: {exc}", original_error=exc
            ) from exc
        except requests.ConnectionError as exc:
            raise RequestError(
                f"网络连接失败，请检查网络或 base_url 配置: {exc}",
                original_error=exc,
            ) from exc
        except requests.RequestException as exc:
            raise RequestError(
                f"HTTP 请求异常: {exc}", original_error=exc
            ) from exc

        # --- 状态码校验 ---
        if not response.ok:
            # 尝试解析服务端返回的错误信息
            try:
                error_body = response.json()
            except json.JSONDecodeError:
                error_body = {"raw": response.text}

            raise ApiError(
                message=error_body.get("msg", error_body.get("message", f"HTTP {response.status_code}")),
                status_code=response.status_code,
                code=error_body.get("code"),
                response_body=error_body,
            )

        # --- JSON 解析 ---
        try:
            data = response.json()
        except json.JSONDecodeError as exc:
            raise ApiError(
                message=f"响应不是合法 JSON: {exc}",
                status_code=response.status_code,
                response_body={"raw": response.text[:500]},
            ) from exc

        return data

    def get(
        self,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        **kwargs,
    ) -> Dict[str, Any]:
        """
        发送 GET 请求。

        参数:
            endpoint (str): API 端点路径，如 ``pythonStock/findByCode``。
            params (dict): URL 查询参数字典。

        返回:
            dict: 服务端 JSON 响应。

        示例:
            >>> data = client._base.get("pythonStock/findByCode", params={"keyword": "000001"})
        """
        return self._request("GET", endpoint, params=params, **kwargs)

    def post(
        self,
        endpoint: str,
        json_body: Optional[Dict[str, Any]] = None,
        **kwargs,
    ) -> Dict[str, Any]:
        """
        发送 POST 请求。

        参数:
            endpoint (str): API 端点路径，如 ``pythonStock/listAll``。
            json_body (dict): JSON 请求体。

        返回:
            dict: 服务端 JSON 响应。

        示例:
            >>> data = client._base.post("pythonStock/listAll", json_body={"pageNum": 1, "pageSize": 10})
        """
        return self._request("POST", endpoint, json_body=json_body, **kwargs)
