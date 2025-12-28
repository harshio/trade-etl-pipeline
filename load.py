from transform import df, error_df
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "mysql+pymysql://root:Stallone234!@localhost:3306/trades"
)

df.to_sql(name="cool_trades", con=engine, if_exists="replace", index=False, chunksize=10000)
error_df.to_sql(name="quarantine-table", con=engine, if_exists="replace", index=False, chunksize=10000)