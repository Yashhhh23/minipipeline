from sqlalchemy import create_engine, text
import config
from s3_connection import S3Client

# Connect to S3 and read file
s3 = S3Client()
df = s3.read_csv("titanic_cleaned.csv")
print("got titanic_cleaned.csv from s3")

# Cast columns to correct types and handle NaN values
df["PassengerId"] = df["PassengerId"].astype(int)
df["Survived"]    = df["Survived"].astype(int)
df["Pclass"]      = df["Pclass"].astype(int)
df["Name"]        = df["Name"].fillna("").astype(str)
df["Sex"]         = df["Sex"].fillna("").astype(str)
df["Age"]         = df["Age"].fillna(0).astype(int)
df["SibSp"]       = df["SibSp"].astype(int)
df["Parch"]       = df["Parch"].astype(int)
df["Ticket"]      = df["Ticket"].fillna("").astype(str)
df["Fare"]        = df["Fare"].round(1).astype(float)
df["Cabin"]       = df["Cabin"].fillna("").astype(str)
df["Embarked"]    = df["Embarked"].fillna("").astype(str)

# Lowercase column names to match PostgreSQL table
df.columns = df.columns.str.lower()

# Connect to PostgreSQL
engine = create_engine(
    f"postgresql://{config.PG_USER}:{config.PG_PASSWORD}@{config.PG_HOST}:{config.PG_PORT}/{config.PG_DATABASE}"
)
print("connected to postgresql")

# Create table if it doesn't exist
with engine.connect() as connection:
    connection.execute(text("""
        CREATE TABLE IF NOT EXISTS "Titanic".titanic (
            passengerid   INT PRIMARY KEY,
            survived      INT,
            pclass        INT,
            name          TEXT,
            sex           TEXT,
            age           INT,
            sibsp         INT,
            parch         INT,
            ticket        TEXT,
            fare          FLOAT,
            cabin         TEXT,
            embarked      TEXT
        )
    """))
    connection.commit()
print("table ready")

# Insert data into PostgreSQL
df.to_sql(
    name      = "titanic",
    con       = engine,
    schema    = "Titanic",
    if_exists = "append",
    index     = False
)
print("file saved in database")