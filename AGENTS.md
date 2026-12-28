# AGENTS.md — 给 Codex / AI Agent 的使用说明

这个仓库是 Elena 的工具库。任务开始前先读 README.md，按任务类型选用工具，不要只看不用。

## 规则
1. 股票/A股数据任务：优先用 scripts/ 下实测脚本（AKShare），不要用 efinance/baostock/新浪全市场/moootdx（实测挂）。
2. 东财 push2 全市场接口会限流封IP，失败不要重试轰炸，改用涨停池/跌停池/龙虎榜等池子接口，或腾讯全市场（慢，约9分钟）。
3. 视频任务：FFmpeg 合成、rembg 抠图分层；真视频生成需N卡，A卡不要尝试本地模型。
4. 深度研究：学 DeerFlow/GPT Researcher/STORM 的方法——多源检索、交叉核对、带来源链接、区分事实/推算/观点。
5. 分析股票必须：复述范围、二阶变量（席位次日兑现比例、谁卖多少）、反证、数据来源链接、标口径（三日榜vs单日榜）。
6. 只推荐/新增实测能跑的工具，破烂删掉，定期清理分类去重。
7. 回答 Elena 用中文，深度思考慢慢想，不要抢答一股脑输出。

## 脚本
- scripts/lhb.py — 拉指定日期龙虎榜（用法: python scripts/lhb.py 20261225）
- scripts/zt_pool.py — 拉涨停/炸板/跌停池（用法: python scripts/zt_pool.py 20261228）
依赖: pip install akshare pandas
