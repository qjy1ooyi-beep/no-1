import sys, akshare as ak
d = sys.argv[1] if len(sys.argv) > 1 else "20261225"
df = ak.stock_lhb_detail_em(start_date=d, end_date=d)
print(df.shape)
print(df.sort_values("龙虎榜净买额", ascending=False).head(20).to_string())
df.to_csv(f"lhb_{d}.csv", index=False)
