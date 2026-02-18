from s3_connection import S3Client

def get_data_from_s3():
    s3 = S3Client()
    df = s3.read_csv("titanic.csv")
    return df