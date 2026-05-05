from pipeline.extract import extract_data
from pipeline.transform import transform_data
from pipeline.quality_checks import run_quality_checks
from pipeline.load import load_data

DATA_PATH = "data/sales.csv"

def run_pipeline():
    print("Extracting data...")
    df = extract_data(DATA_PATH)

    print("Transforming data...")
    df = transform_data(df)

    print("Running quality checks...")
    issues = run_quality_checks(df)

    if issues:
        print("Data quality issues found:")
        for issue in issues:
            print("-", issue)
        return

    print("Loading data into database...")
    load_data(df)

    print("Pipeline completed successfully.")

if __name__ == "__main__":
    run_pipeline()