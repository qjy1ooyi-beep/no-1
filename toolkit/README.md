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

十组自测使用本地样本，涵盖换手率的单位、区间边界与重复记录检查。在线行情需另外测试。

## 协作维护

新增工具时更新 packages.in 和 requirements.txt，在独立环境重跑安装和测试。提交前检查双方最新改动，保留彼此的文件。请勿提交账户凭据、个人数据或本地环境。

## 扩展工具

目前共 45 个直接选用的工具，含依赖共 109 个包。增加了交易日历 exchange-calendars、表格读取 python-calamine、绘图和导出 Altair 与 vl-convert-python、数据校验 jsonschema、简繁转换 OpenCC、PDF 处理 pypdf 和图片相似度比较 ImageHash。

## 个股换手率

在仓库根目录执行以下命令。示例通过 AKShare 的新浪接口读取单只股票的日线，按成交股数和流通股本复核换手率，再转为百分数。输出文件需使用新路径。在线服务可能限流，请勿高频批量请求。

```sh
toolkit/.venv/bin/python toolkit/fetch_daily.py sz000001 20250106 20250110 daily.csv
```

日线输出含 code、date 和 turnover_pct。需要另外提供已按同一股票和日期对齐的昨日筹码剩余百分数 retained_pct。日期采用 YYYY-MM-DD，代表换手发生日。所有比例按百分数填写，5 表示 5%。请勿用 100 减换手率代替筹码剩余。个人数据请保存在公共仓库之外。

```sh
toolkit/.venv/bin/python toolkit/turnover.py pairs.csv summary.csv
```

输入支持 UTF-8 CSV、Excel 第一张表或 Parquet。每只股票每天只保留一行，重复和空值会报错。输出 40 档，按 (0%, 1%] 到 (39%, 40%] 分组，排除零换手及超过 40% 的记录。upper_pct 为档位上限，samples 为股票日记录数，stocks 为不同股票数，mean_retained_pct 为各档按股票日等权的筹码剩余均值。无样本的均值留空。

## 媒体检查与其他工具

在仓库根目录运行以下命令，读取本地媒体的时长、编码、分辨率、平均帧率、采样率和声道数。脚本只读文件头和流信息，缺少的参数可能显示为 null。完整性检查还需要解码。

```sh
toolkit/.venv/bin/python toolkit/media_info.py video.mp4
```

- PyAV 读取音视频流，pyloudnorm 测量响度，soxr 转换采样率，Mutagen 读取音频元数据，srt 处理字幕时间轴。
- scikit-learn 支持建模和评估，ta 计算常用技术指标。
- ReportLab 生成 PDF，docx2txt 提取 Word 文本，pypinyin 将中文转成拼音。
