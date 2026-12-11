
#Import libraries
import click
import pandas as pd
from sqlalchemy import create_engine

#install tqdm progress viewer
# tqdm is a library that allows you to add a progress bar to your loops in Python. 
# as it provides visual feedback on the progress of the operation. 
# get_ipython().system('uv add tqdm')
from tqdm.auto import tqdm


#confirming the version and location of pandas installed
# pd.__file__


# #### Creating a dict to pass dtypes for update
dtype = {
    "VendorID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "RatecodeID": "Int64",
    "store_and_fwd_flag": "string",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "payment_type": "Int64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "congestion_surcharge": "float64"
}


parse_dates = [
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime"
]


# df = pd.read_csv(
#     prefix + 'yellow_tripdata_2021-01.csv.gz',
#     dtype=dtype,
#     parse_dates=parse_dates
# )



@click.command()
@click.option('--year', default=2021, type=click.IntRange(min=1), show_default=True)
@click.option('--month', default=1, type=click.IntRange(1, 12), show_default=True)
@click.option('--pg-user', default='root', show_default=True)
@click.option('--pg-pass', default='root', show_default=True)
@click.option('--pg-host', default='localhost', show_default=True)
@click.option('--pg-port', default=5432, type=click.IntRange(1, 65535), show_default=True)
@click.option('--pg-db', default='ny_taxi', show_default=True)
@click.option('--chunksize', default=100000, type=click.IntRange(min=1), show_default=True)
@click.option('--target-table', default='yellow_taxi_data', show_default=True)
def run(year, month, pg_user, pg_pass, pg_host, pg_port, pg_db, chunksize, target_table):
    prefix = 'https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow/'
    url = f'{prefix}/yellow_tripdata_{year}-{month:02d}.csv.gz'

    # #### Create Engine
    engine = create_engine(f'postgresql://{pg_user}:{pg_pass}@{pg_host}:{pg_port}/{pg_db}')
    # print(pd.io.sql.get_schema(df, name =target_table,con=engine))


    # because of the length of the data, we will need to ingest in chucks
    #loading the data into the the yellow_taxi_data table in chucks
    df_iter = pd.read_csv(
        url,
        dtype=dtype,
        parse_dates=parse_dates,
        iterator= True,
        chunksize = chunksize
    ) 

    first = True
    for df_chunk in tqdm(df_iter):
        if first:
            df_chunk.head(n=0).to_sql(name= target_table,con= engine, if_exists='replace')
            first = False
        df_chunk.to_sql(name= target_table,con= engine, if_exists='append')
    
if __name__ == '__main__':
    run()
