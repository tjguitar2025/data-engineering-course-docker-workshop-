import click
import duckdb

ZONES_CSV_URL = (
    "https://d37ci6vzurychx.cloudfront.net/misc/taxi_zone_lookup.csv"
)


@click.command()
@click.option("--service", default="yellow", show_default=True)
@click.option("--year", default=2026, show_default=True, type=int)
@click.option("--month", default=1, show_default=True, type=int)
@click.option("--db-path", default="nyc_taxi.duckdb", show_default=True)
def main(service, year, month, db_path):
    trips_url = (
        f"https://d37ci6vzurychx.cloudfront.net/trip-data/"
        f"{service}_tripdata_{year}-{month:02d}.parquet"
    )
    table_name = f"{service}_tripdata_{year}_{month:02d}"

    con = duckdb.connect(db_path)
    try:
        con.execute(
            f"CREATE OR REPLACE TABLE {table_name} AS "
            f"SELECT * FROM read_parquet('{trips_url}')"
        )
        con.execute(
            "CREATE OR REPLACE TABLE taxi_zone_lookup AS "
            f"SELECT * FROM read_csv_auto('{ZONES_CSV_URL}', header=True)"
        )
        count = con.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0]
        print(f"Loaded {count:,} rows into {db_path}:{table_name}")
    finally:
        con.close()


if __name__ == "__main__":
    main()
