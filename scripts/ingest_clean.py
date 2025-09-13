import polars as pl
from pathlib import Path # just importing the paths that were set up earlier


RAW = Path("data/raw/web_Events_raw.csv")
OUT = Path("dbt/seeds/web_Events_clean.csv")

df = pl.read_csv(RAW) # read into memory


#cant use the latest polars will have to do the following
parsed = (
    pl.col("event_ts")
      .str.strptime(pl.Datetime, format="%Y-%m-%dT%H:%M:%SZ", strict=False)
      # .dt.replace_time_zone("UTC")   # if you want tz metadata
      # .dt.cast_time_unit("ms")       # if you want ms precision
)

#standardise case, Parse timestamp, derive date/hour
df = (
    df.with_columns( [
        pl.col("utm_source").str.to_lowercase(),
        pl.col("page").str.to_lowercase(),
        pl.col("event").str.to_lowercase(),
        parsed.alias("event_ts_dt")
    ])
    .with_columns(
        [
            pl.col("event_ts_dt").dt.date().alias("event_date"),
            pl.col("event_ts_dt").dt.hour().alias("event_hour"),
        ]
    )
    .select([
        pl.col("event_ts_dt").dt.date().alias("event_ts"),
        "event_date",
        "event_hour",
        pl.col("customer_id").cast(pl.Int64),
        "page",
        "utm_source",
        "event",
        ]
    )
)

OUT.parent.mkdir(parents=True, exist_ok=True)
df.write_csv(OUT)
print(f"wrote {OUT} rows={df.height}")

