from src.extract import extract_data
from src.transform import transform_data
from src.load import push_folder_to_github

FOLDER_TO_PUSH = "C:/Users/Harsha/Documents/Level7AICourse/Module 16 - Software Engineering/Day 2/ProductReviews-ETL-ML-Pipeline-main"
GITHUB_REPO_URL = "https://github.com/HarshaM13/Module16.git"
COMMIT_MSG = "Initial commit"

def main():
    df_reviews, products_df = extract_data()
    combined_df = transform_data(df_reviews, products_df)
    push_folder_to_github(FOLDER_TO_PUSH, GITHUB_REPO_URL, COMMIT_MSG)  # publishes processed dataset
    print("Pipeline completed successfully!")

if __name__ == "__main__":
    main()
