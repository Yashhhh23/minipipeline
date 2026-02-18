from ETL_MAIN import DataTransformer
from s3_connection import S3Client

transformer = DataTransformer()
df = transformer.run_all()
print(df.head(10))
print(df.isnull().sum())
s3 = S3Client()
s3.upload_csv(df, "titanic_cleaned.csv")