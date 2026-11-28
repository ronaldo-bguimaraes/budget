import polars as pl

df = pl.read_csv("faturas/*.csv")

print(df)
