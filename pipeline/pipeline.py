import sys
import pandas as pd

print(f'Arguments  {sys.argv}')
month = int(sys.argv[1])
df = pd.DataFrame({"day":[1,2,4], "passengers":[5,6,7]})
df['month'] = month
print(df.head())

print(f'Hello from pipeline, month= {month}')
df.to_parquet(f'pipeline_{month}.parquet', index=False)
print(f'File pipeline_{month}.parquet created successfully.')
