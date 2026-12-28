import sys, akshare as ak
d = sys.argv[1] if len(sys.argv) > 1 else "20261228"
for name, fn in [("涨停", ak.stock_zt_pool_em), ("炸板", ak.stock_zt_pool_zbgc_em), ("跌停", ak.stock_zt_pool_dtgc_em)]:
    df = fn(date=d)
    print(name, df.shape)
    print(df.head(20).to_string())
    df.to_csv(f"{name}_{d}.csv", index=False)
