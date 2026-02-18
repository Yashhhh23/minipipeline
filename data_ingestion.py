import requests
from s3_connection import S3Client

# this is where my data lives on the internet
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"

try:
    response = requests.get(url)
    s3 = S3Client()
    s3.upload_raw(response.content, "titanic.csv")

except Exception as e:
    print(f"something went wrong: {e}")