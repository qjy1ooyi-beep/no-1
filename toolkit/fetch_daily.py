"""从新浪读取单只 A 股的日换手率。"""

import argparse
import re
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd


def normalize(df, code):
    if df.empty:
        raise ValueError("未取得日线数据")
    dates = pd.to_datetime(df["date"], errors="raise")
    ratio = df["turnover"].astype(float)
    shares = df["outstanding_share"].astype(float)
    if dates.isna().any() or dates.duplicated().any() or (shares <= 0).any():
        raise ValueError("日期或流通股本异常")
    if (
        not np.isfinite(ratio).all()
        or (ratio < 0).any()
        or not np.allclose(ratio, df["volume"] / shares, atol=1e-6)
    ):
        raise ValueError("换手率与成交股数、流通股本不一致")
    return pd.DataFrame(
        {
            "code": code,
            "date": dates.dt.strftime("%Y-%m-%d"),
            "turnover_pct": ratio * 100,
        }
    ).sort_values("date")


def main():
    import akshare as ak

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("code")
    parser.add_argument("start")
    parser.add_argument("end")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r"(sh|sz)[0-9]{6}", args.code):
        parser.error("代码示例为 sz000001")
    start, end = [datetime.strptime(s, "%Y%m%d") for s in (args.start, args.end)]
    if start > end:
        parser.error("开始日期晚于结束日期")
    df = ak.stock_zh_a_hist_sina(
        symbol=args.code, start_date=args.start, end_date=args.end
    )
    out = normalize(df, args.code)
    out.to_csv(args.output, index=False, mode="x", encoding="utf-8-sig")
    print(f"已导出 {len(out)} 行日换手率")


if __name__ == "__main__":
    main()
