from extract import df 
import pandas as pd 
error_df = pd.DataFrame(
    { "trade_id": pd.Series(dtype="string"), 
     "fund_id": pd.Series(dtype="string"), 
     "trade_date": pd.Series(dtype="string"), 
     "amount": pd.Series(dtype="string"), 
     "currency": pd.Series(dtype="string"), 
     "trade_type": pd.Series(dtype="string"), 
     "source_system": pd.Series(dtype="string"), 
     "ingest_ts": pd.Series(dtype="datetime64[ns]"), 
     }) 
raw_amount = df["amount"] 
invalid_mask = ( 
    raw_amount.notna() & pd.to_numeric(raw_amount, errors="coerce").isna() 
    ) 
mask = raw_amount.isna() 
invalid_rows = df.loc[invalid_mask].copy() 
other_invalid_rows = df.loc[mask].copy() 
error_df = pd.concat([error_df, invalid_rows], ignore_index=True) #all the non-numeric strings 
error_df = pd.concat([error_df, other_invalid_rows], ignore_index=True) 
df["amount"] = pd.to_numeric(df["amount"], errors="coerce") #now all the nulls 
df = df[df["amount"].notna()].copy() 
raw_date = df["trade_date"] 
invalid_mask = ( 
    raw_date.notna() & pd.to_datetime(raw_date, errors="coerce", format="mixed").isna() 
    ) 
mask = raw_date.isna() 
invalid_rows = df.loc[invalid_mask].copy() 
other_invalid_rows = df.loc[mask].copy() 
error_df = pd.concat([error_df, invalid_rows], ignore_index=True) #all the non-date strings 
error_df = pd.concat([error_df, other_invalid_rows], ignore_index=True) #now all the nulls 
df["trade_date"] = pd.to_datetime(df["trade_date"], errors="coerce", format="mixed")
