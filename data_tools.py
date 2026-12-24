from collections.abc import Sequence

import click
import pandas as pd

from queries import TickType, QUERY_INFO_LIST

def load_files(prefix: str, joiner: str = '-') -> list[pd.DataFrame]:
    return [pd.read_parquet(f'{prefix}{joiner}{x}.parquet') 
            for x in range(len(QUERY_INFO_LIST))]

def combine_query_results(results: Sequence[pd.DataFrame]) -> pd.DataFrame:
    for x in range(len(results)):
        # Ensure all tick columns are Int32, and sorted by it
        results[x] = results[x].astype({"tick": "int32"}).sort_values(by="tick")

        # Fill NAN values where appropriate
        if QUERY_INFO_LIST[x].tickType == TickType.ZeroDefault:
            results[x] = results[x].fillna(0)
        elif QUERY_INFO_LIST[x].tickType == TickType.NeedsInterpolation:
            results[x] = results[x].ffill()

    interpolated_queries = []
    remaining_queries = []

    # Split into interpolated and normal queries
    for x in range(len(QUERY_INFO_LIST)):
        if QUERY_INFO_LIST[x].tickType == TickType.NeedsInterpolation:
            interpolated_queries.append(x)
        else:
            remaining_queries.append(x)

    # Start with joining normal query results
    assert len(remaining_queries) > 0, "No non-interpolated query to base tick column on!"
    combined = results[remaining_queries.pop()]

    for x in remaining_queries:
        combined.merge(results[x], how="inner", on="tick")
    combined = combined.sort_values(by="tick")
    print(combined)

    # Add in interpolated results
    for x in interpolated_queries:
        if QUERY_INFO_LIST[x].tickType == TickType.ZeroDefault:
            results[x] = results[x].sort_values(by="tick").fillna(0)
        else:
            results[x] = results[x].sort_values(by="tick").ffill()
        combined = pd.merge_asof(combined, results[x], on="tick",
                      tolerance=None, allow_exact_matches=True, direction="backward")
        print(combined)

    return combined


@click.command()
@click.argument('prefix')
def test(prefix):
    print("test")
    combined = combine_query_results(load_files(prefix))
    combined.to_parquet(f'{prefix}-combined.parquet')

if __name__ == "__main__":
    print("main")
    test()
