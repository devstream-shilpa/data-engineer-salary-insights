"""Load the raw survey CSV files into a local DuckDB database."""
import duckdb

con = duckdb.connect('survey.duckdb')

for year in (2025, 2026):
    con.sql(f"""
        CREATE OR REPLACE TABLE s{year} AS
        SELECT * FROM read_csv_auto('data/survey_{year}.csv', all_varchar = true)
    """)
    count = con.sql(f"SELECT COUNT(*) FROM s{year}").fetchone()[0]
    print(f"s{year}: {count:,} responses")
