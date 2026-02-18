from s3_connection import S3Client

try:
    s3 = S3Client()
    df = s3.read_csv("titanic.csv")
    print("first 10 rows:")
    print(df.head(10))
    print(df.isnull().sum())
    print(df.info())

except Exception as e:
    print(f"something went wrong: {e}")