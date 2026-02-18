from data_extraction_ import get_data_from_s3
class DataTransformer:

    def __init__(self):
        self.df = get_data_from_s3()
    def drop_duplicates(self):
        before = len(self.df)
        self.df = self.df.drop_duplicates()
        after  = len(self.df)
        print(f"removed {before - after} duplicate rows ")
        return self
    def encode_gender(self):
        self.df["Sex"] = self.df["Sex"].replace({"male": "M", "female": "F"})
        print("male to M and female to F ")
        return self
    def age_to_int(self):
        self.df["Age"] = self.df["Age"].fillna(0).astype(int)
        print("age to int ")
        return self
    def round_fare(self):
        self.df["Fare"] = self.df["Fare"].round(1)
        print("fare rounded to 1 decimal")
        return self
    def get_df(self):
        return self.df
    def run_all(self):
        # run all the cleaning steps one by one
        return (self
                .drop_duplicates()
                .encode_gender()
                .age_to_int()
                .round_fare()
                .get_df())