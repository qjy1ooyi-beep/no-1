"""按换手率区间汇总已配对的昨日筹码剩余数据。"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd


def load_pairs(path):
    path = Path(path)
    if path.suffix.lower() in {".xlsx", ".xls"}:
        return pd.read_excel(path, engine="calamine", dtype={"code": str})
    if path.suffix.lower() == ".parquet":
        return pd.read_parquet(path)
    if path.suffix.lower() == ".csv":
        return pd.read_csv(path, dtype={"code": str}, encoding="utf-8-sig")
    raise ValueError("仅支持 CSV、Excel 或 Parquet")


def summarize(data):
    df = data[["code", "date", "turnover_pct", "retained_pct"]].copy()
    df["code"] = df.code.astype("string").str.strip()
    df["date"] = pd.to_datetime(df.date.astype(str), format="%Y-%m-%d").dt.normalize()
    if df.isna().any().any() or df.code.eq("").any():
        raise ValueError("输入有空值")
    if df.duplicated(["code", "date"]).any():
        raise ValueError("同一股票同一日期有重复记录")
    for name in ["turnover_pct", "retained_pct"]:
        df[name] = pd.to_numeric(df[name], errors="raise")
        if not np.isfinite(df[name]).all() or (df[name] < 0).any():
            raise ValueError("百分数必须为有限非负数")
    if (df.retained_pct > 100).any():
        raise ValueError("剩余比例不能超过 100%")
    df = df[df.turnover_pct.between(0, 40, inclusive="right")].copy()
    df["upper_pct"] = np.ceil(df.turnover_pct).astype(int)
    result = (
        df.groupby("upper_pct")
        .agg(
            samples=("code", "size"),
            stocks=("code", "nunique"),
            mean_retained_pct=("retained_pct", "mean"),
        )
        .reindex(range(1, 41))
    )
    for col in ["samples", "stocks"]:
        result[col] = result[col].fillna(0).astype(int)
    return result.reset_index()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path, help="新 CSV 文件路径")
    args = parser.parse_args()
    df = load_pairs(args.input)
    out = summarize(df)
    out.to_csv(args.output, index=False, encoding="utf-8-sig", mode="x")
    print(
        f"共 {len(df)} 行，纳入 {out.samples.sum()} 行，区间外 {len(df) - out.samples.sum()} 行"
    )


if __name__ == "__main__":
    main()
