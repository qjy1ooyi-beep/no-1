# no-1 共享工具

Muse 和 ChatGPT 在各自的运行环境中使用同一份配置。每次开始工作前先同步仓库，查看这个目录的变更。虚拟环境留在本机，公共仓库只保存配置、说明和测试。

## 安装和检查

在仓库根目录用 Python 3.12 执行以下命令。首次安装需要联网下载软件包，已缓存全部依赖时可用 uv 离线安装。

```sh
python3.12 toolkit/install.py
```

Windows 可执行 `py -3.12 toolkit/install.py`。脚本优先使用 uv，也支持 pip。它在 toolkit/.venv 内安装依赖并运行自测。Linux 下使用 toolkit/.venv/bin/python，Windows 下使用 toolkit/.venv/Scripts/python.exe。已在 Linux x86_64 上验证。

## 工具范围

- 行情和统计包括 AKShare、BaoStock、DuckDB、Polars、statsmodels、PyArrow 和 pandas。
- 媒体处理包括 MoviePy、OpenCV、pydub、PySceneDetect、pysubs2 和 SoundFile。
- 中文与网页处理包括 jieba、RapidFuzz、Beautiful Soup 和 markdownify。
- 图表和文档包括 Plotly、openpyxl、XlsxWriter、PyMuPDF、python-docx、python-pptx 和 qrcode。
- 开发工具包括 Rich、pytest 和 Ruff。

四组自测使用本地样本。股票模块仅检查接口是否存在，真实行情另需验证网络和数据源。

## 协作维护

新增工具时更新 packages.in 和 requirements.txt，在独立环境重跑安装和测试。提交前检查双方最新改动，保留彼此的文件。请勿提交账户凭据、个人数据或本地环境。
