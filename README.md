# 1号仓库 — 好用工具收藏

Muse 维护，2026-12-28 清理版：删重复、删实测不能用的、按用途分类。标 ✅ 的是实测能跑的。

## 1. 股票数据与分析（Elena 常用）
- ✅ [AKShare](https://github.com/akfamily/akshare) — A股数据接口，龙虎榜/跌停池实测能用（全市场快照会被东财限流）
- [InStock](https://github.com/myhhub/stock) — A股量化全流程：龙虎榜/资金流/涨停原因，1.4万星
- [CNEquity](https://github.com/rootSunc/CNEquity) — A股本地数据湖，88数据集含龙虎榜/北向，MCP原生
- [RQAlpha](https://github.com/ricequant/rqalpha) — A股回测框架，正确处理T+1/涨跌停
- [Backtrader](https://github.com/mementum/backtrader) — 经典回测框架（A股需自补规则）
- [Tushare](https://github.com/waditu/tushare) — 财经数据接口（需token）
- [vnpy](https://github.com/vnpy/vnpy) — 量化交易框架
> 实测不能用已删：efinance全市场、baostock、新浪全市场、mootdx。腾讯全市场能用但慢（约9分钟）。

## 2. AI Agent 与深度研究（让我干活更深）
- [DeerFlow](https://github.com/bytedance/deer-flow) — 字节SuperAgent，子Agent+记忆+沙箱，8.7万星
- [GPT Researcher](https://github.com/assafelovic/gpt-researcher) — 自主深度研究带引用，3.1万星
- [STORM](https://github.com/stanford-oval/storm) — 斯坦福多视角研究，3.2万星
- [browser-use](https://github.com/browser-use/browser-use) — 让AI操作浏览器，12.4万星
- [LangChain](https://github.com/langchain-ai/langchain) — Agent开发框架，15万星
- [n8n](https://github.com/n8n-io/n8n) — 工作流自动化，21.6万星
- [Dify](https://github.com/langgenius/dify) — AI应用/RAG平台，16.4万星
- [Crawl4AI](https://github.com/unclecode/crawl4ai) — 网页抓取转Markdown，8.9万星
- [Playwright](https://github.com/microsoft/playwright) — 浏览器自动化，10.4万星
- [MCP Servers](https://github.com/modelcontextprotocol/servers) — 官方MCP工具集
- [DSPy](https://github.com/stanfordnlp/dspy) — 斯坦福提示词优化框架，3.97万星（给开发者调系统用）
- [Awesome Context Engineering](https://github.com/Meirtz/Awesome-Context-Engineering) — 上下文工程综述

## 3. Agent 记忆（越用越懂你，方法参考）
- [Mem0](https://github.com/mem0ai/mem0) — 通用外挂记忆层，7.1万星
- [Hindsight](https://github.com/hindsightai/hindsight) — 推理型记忆反思闭环，7.7万星
- [Graphiti](https://github.com/getzep/graphiti) — 时序知识图谱记忆，3.4万星
- [Cognee](https://github.com/topoteretes/cognee) — 图谱+向量记忆，3.4万星
- [Letta](https://github.com/letta-ai/letta) — 原MemGPT，自编辑记忆，2.6万星

## 4. 中文处理
- ✅ [jieba](https://github.com/fxsjy/jieba) — 中文分词，已安装实测
- [HanLP](https://github.com/hankcs/HanLP) — 中文NLP全家桶，3.66万星（未装，参考）
> 说明：分词工具治不了大模型理解范围的问题，理解靠想透。

## 5. 视频制作
- ✅ [FFmpeg](https://github.com/FFmpeg/FFmpeg) — 音视频处理，做视频靠它合成
- ✅ [rembg](https://github.com/danielgatis/rembg) — AI抠图分层，实测用过
- [Remotion](https://github.com/remotion-dev/remotion) — React写代码做视频，8.2万星
- [Manim](https://github.com/ManimCommunity/manim) — 数学动画引擎，9.8万星
- [Motion Canvas](https://github.com/motion-canvas/motion-canvas) — TypeScript动画，2.2万星
- [MoviePy](https://github.com/Zulko/moviepy) — Python剪视频
- [OpenCV](https://github.com/opencv/opencv) — 计算机视觉
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) — 万能视频下载，21.9万星
- [OBS Studio](https://github.com/obsproject/obs-studio) — 录屏直播
- [LosslessCut](https://github.com/mifi/lossless-cut) — 无损剪切
- [HandBrake](https://github.com/HandBrake/HandBrake) — 视频转码

## 6. 开源真视频生成（需N卡，Elena的6750是A卡暂用不了）
- [Wan2.1](https://github.com/Wan-Video/Wan2.1) — 通义万相真视频生成
- [CogVideoX](https://github.com/zai-org/CogVideo) — 智谱文生/图生视频
- [LTX-Video](https://github.com/Lightricks/LTX-Video) — 速度快
- [HunyuanVideo](https://github.com/Tencent-Hunyuan/HunyuanVideo) — 腾讯混元

## 7. 本地AI
- [Ollama](https://github.com/ollama/ollama) — 本地跑大模型，19.2万星
- [Open WebUI](https://github.com/open-webui/open-webui) — 本地模型界面，16.2万星
- [ComfyUI](https://github.com/Comfy-Org/ComfyUI) — AI绘图/视频工作流，15.3万星
- [Stable Diffusion WebUI](https://github.com/AUTOMATIC1111/stable-diffusion-webui) — AI绘图经典界面，16.6万星
- [Whisper](https://github.com/openai/whisper) — 语音转文字，11.6万星

## 8. Windows 日常与网络
- [v2rayN](https://github.com/2dust/v2rayN) — Windows代理客户端
- [sing-box](https://github.com/SagerNet/sing-box) — 代理核心
- [Clash Verge Rev](https://github.com/clash-verge-rev/clash-verge-rev) — Clash客户端
- [PowerToys](https://github.com/microsoft/PowerToys) — 微软工具集
- [7-Zip](https://github.com/ip7z/7zip) — 压缩解压
- [LocalSend](https://github.com/localsend/localsend) — 跨设备传文件
- [ShareX](https://github.com/ShareX/ShareX) — 截图录屏
- [qBittorrent](https://github.com/qbittorrent/qBittorrent) — BT下载
- [Motrix](https://github.com/agalwood/Motrix) — 全能下载器
- [Bitwarden](https://github.com/bitwarden/clients) — 密码管理器

## 9. 开发
- [VS Code](https://github.com/microsoft/vscode) — 编辑器
- [Windows Terminal](https://github.com/microsoft/terminal) — 终端
- [Git](https://github.com/git/git) — 版本管理
