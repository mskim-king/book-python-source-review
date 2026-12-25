# 분석 도구 맛보기: pandas (외부 패키지, 이 환경에 이미 설치되어 있었습니다)
import pandas as pd

df = pd.read_csv("data/monthly_sales.csv")
print(pd.__version__)
print(df.shape)
print(df.groupby("region")["amount"].sum())
print(df.pivot_table(index="month", columns="region", values="amount", aggfunc="sum"))
