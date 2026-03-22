import requests
import pandas as pd
from requests.exceptions import ConnectionError, HTTPError, Timeout


# -------------------- EXTRACT -------------------- #
def extract(url: str) -> pd.DataFrame:
    try:
        with requests.Session() as s:
            response = s.get(url, timeout=10)
            response.raise_for_status()

            df = pd.read_html(response.content)[0]

            return df

    except ConnectionError:
        print("Network Error, check your internet connection")
    except Timeout:
        print("Processing time exceeded")
    except HTTPError as e:
        print(f"HTTP error occurred: {e}")

    return pd.DataFrame()


# -------------------- TRANSFORM -------------------- #
def remove_last_row(df: pd.DataFrame) -> pd.DataFrame:
    return df.iloc[:-1].copy()


def format_names(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["Athlete"] = (
        df["Athlete"]
        .str.split(",")
        .str[::-1]
        .str.join(" ")
        .str.strip()
    )
    return df


def fill_missing(df: pd.DataFrame) -> pd.DataFrame:
    return df.fillna(0)


def convert_types(df: pd.DataFrame) -> pd.DataFrame:
    df["Grand Total"] = pd.to_numeric(df["Grand Total"], errors="coerce").fillna(0)
    return df


# -------------------- LOAD -------------------- #
def load_data(df: pd.DataFrame, output_file: str) -> None:
    df.to_csv(output_file, index=False)


# -------------------- PIPELINE -------------------- #
def run_pipeline(url: str, output_file: str) -> pd.DataFrame:
    df = extract(url)

    df = (
        df.pipe(remove_last_row)
          .pipe(fill_missing)
          .pipe(format_names)
          .pipe(convert_types)
    )

    load_data(df, output_file)
    return df


# -------------------- ANALYSIS -------------------- #
def country_medal_summary(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("Country")["Grand Total"]
        .sum()
        .reset_index()
    )

def top_10_medal_soviet_union(df: pd.DataFrame) -> pd.DataFrame:
    Soviet = df[df["Country"] == "Soviet Union"].iloc[:10]
    return Soviet


# -------------------- MAIN -------------------- #
def main():
    url = "https://www.theguardian.com/sport/datablog/2012/jun/25/olympic-medal-winner-list-data"
    output_file = "../data/outputfile.csv"

    df = run_pipeline(url, output_file)

    summary = country_medal_summary(df)
    top10 = top_10_medal_soviet_union(df)

    print(df.head())
    print(summary.head())
    print(top10)


if __name__ == "__main__":
    main()