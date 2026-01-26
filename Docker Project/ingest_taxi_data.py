import click
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy import BigInteger, Text

@click.command()
@click.option('--pg_user', default='postgres', help='Username for postgres')
@click.option('--pg_pass', default='postgres', help='Password for postgres')
@click.option('--pg_host', default='localhost', help='Host for postgres')
@click.option('--pg_port', default=5433, help='Port for postgres')
@click.option('--pg_db', default='ny_taxi', help='Database name for postgres')
@click.option('--year', default=2025, type=int, help='Year of the taxi data')
@click.option('--month', default=11, type=int, help='Month of the taxi data')
@click.option('--target_table_taxi', default='taxi_data', help='Table name for taxi trips')
@click.option('--target_table_zone', default='zones', help='Table name for zones')
@click.option('--chunksize', default=10000, help='Chunk size for uploading data')
def run(pg_user, pg_pass, pg_host, pg_port, pg_db, year, month, target_table_taxi, target_table_zone, chunksize):

    url_trip_data = f'https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_{year}-{month:02d}.parquet'
    url_zones = f'https://github.com/DataTalksClub/nyc-tlc-data/releases/download/misc/taxi_zone_lookup.csv'

    df_trip_data = pd.read_parquet(url_trip_data, engine='fastparquet')
    df_zones = pd.read_csv(url_zones)
    len(df_trip_data)
    len(df_zones)


    engine = create_engine(f'postgresql://{pg_user}:{pg_pass}@{pg_host}:{pg_port}/{pg_db}')

    df_trip_data.to_sql(name=target_table_taxi, con=engine, if_exists='replace', chunksize=chunksize)

    print("Done! Data uploaded to table: Green taxi_data")


    sql_zones_schema = {
    'LocationID': BigInteger(),
    'Borough': Text(),
    'Zone': Text(),
    'service_zone': Text()
    }

    df_zones.to_sql(name='zones', con=engine, if_exists='replace', index=False, dtype=sql_zones_schema)

    print("Successfully uploaded zones table!")

if __name__ == '__main__':
    run()







