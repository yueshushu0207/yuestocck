"""
yueStock setup.py
=================

打包配置文件，用于构建可分发的 Python 包。

功能:
    - 定义包元数据（名称、版本、作者等）
    - 声明运行时依赖（requests）
    - 配置 PyPI 上传参数

使用方式:
    1. 本地可编辑安装:
       pip install -e .

    2. 生成分发包:
       python setup.py sdist bdist_wheel

    3. 上传至 PyPI:
       python -m twine upload dist/*
"""

from setuptools import setup, find_packages

# =============================================================================
# 包元数据
# =============================================================================
PACKAGE_NAME = "yueStock"            # PyPI 上的包名（pip install yueStock）
MODULE_NAME = "topStock"             # 导入时的模块名（import topStock）
VERSION = "1.0.0"                    # 初始版本号，遵循语义化版本规范
AUTHOR = "金亥跃江聊量化"                    # 作者名称
AUTHOR_EMAIL = ""                    # 作者邮箱（如有可填写）
DESCRIPTION = "金亥跃江 股票数据 Python SDK — 对接 yueshushu.top StockApi 后端接口"
LONG_DESCRIPTION = """
yueStock 是悦书树（yueshushu.top）股票数据平台的官方 Python SDK，
将 Java 后端暴露的 REST API 封装为简洁的 Python 调用方式。

主要特性:
    - 完整覆盖 9 大业务模块、62 个接口
    - 统一的 Authorization Token 鉴权机制
    - 支持股票交易、行情历史、板块分析、AI 预测、节假日查询等功能
    - 纯 requests 实现，零重量级依赖

安装:
    pip install yueStock

快速开始:
    from topStock import StockClient

    client = StockClient(token="your_api_token")
    deals = client.trade.deal()
    stocks = client.stock.find_by_code(keyword="000001")
"""
URL = "https://www.yueshushu.top/Stock"   # 项目主页
LICENSE = "MIT"                      # 开源协议

# =============================================================================
# 依赖声明
# =============================================================================
INSTALL_REQUIRES = [
    "requests>=2.20.0",              # HTTP 请求库，2.20+ 支持 TLS 1.3 及安全修复
]

# 开发/测试额外依赖（安装时不会自动安装，需手动指定）
EXTRAS_REQUIRE = {
    "dev": [                         # 开发环境依赖
        "pytest>=6.0",               # 单元测试框架
        "pytest-cov",                # 测试覆盖率统计
        "twine>=3.0",                # PyPI 上传工具
        "wheel",                     # 构建 wheel 分发包
    ],
    "docs": [                        # 文档构建依赖
        "sphinx>=4.0",               # 文档生成器
        "sphinx-rtd-theme",          # ReadTheDocs 主题
    ],
}

# =============================================================================
# 分类标签
# =============================================================================
CLASSIFIERS = [
    "Development Status :: 4 - Beta",
    "Intended Audience :: Developers",
    "Intended Audience :: Financial and Insurance Industry",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.8",
    "Programming Language :: Python :: 3.9",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Programming Language :: Python :: 3.13",
    "Topic :: Office/Business :: Financial :: Investment",
    "Topic :: Software Development :: Libraries :: Python Modules",
]

# =============================================================================
# 执行 setup
# =============================================================================
setup(
    # --- 基本信息 ---
    name=PACKAGE_NAME,               # PyPI 包名
    version=VERSION,                 # 版本号
    author=AUTHOR,                   # 作者
    author_email=AUTHOR_EMAIL,       # 作者邮箱
    description=DESCRIPTION,         # 简短描述（PyPI 列表页显示）
    long_description=LONG_DESCRIPTION,  # 详细描述（PyPI 详情页显示）
    long_description_content_type="text/plain",  # 长描述格式
    url=URL,                         # 项目主页
    license=LICENSE,                 # 开源协议

    # --- 包发现与包含 ---
    packages=find_packages(include=[MODULE_NAME, f"{MODULE_NAME}.*"]),
    include_package_data=True,       # 包含 MANIFEST.in 中声明的非代码文件
    zip_safe=False,                  # 不允许以 zip 形式安装（便于调试）

    # --- 依赖管理 ---
    python_requires=">=3.8",         # Python 最低版本要求
    install_requires=INSTALL_REQUIRES,
    extras_require=EXTRAS_REQUIRE,

    # --- 分类与关键字 ---
    classifiers=CLASSIFIERS,
    keywords="stock finance quantitative trading api sdk 股票 量化 金融",

    # --- 入口点（CLI 命令，可选）---
    # entry_points={
    #     "console_scripts": [
    #         "topstock=topStock.cli:main",
    #     ],
    # },

    # --- 构建配置 ---
    # 使用 setuptools_scm 自动从 git tag 读取版本号（可选）
    # setup_requires=["setuptools_scm"],
    # use_scm_version=True,
)
