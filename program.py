import pandas as pd


class Data:
    def __init__(self, data : pd.DataFrame):
        self.data = data

    def similar_count(self):
        count = self.data.duplicated().sum()
        print(f'Количество повторяющихся строк в наборе данных: {count}')

    def __invert__(self):
        df_unique = self.data.drop_duplicates()
        return df_unique.to_csv('var1_unique.csv')
    
    def divide(self):
        df_fiz = self.data[self.data["Участники гражданского оборота"] == "физ. лицо"]
        df_yur = self.data[self.data["Участники гражданского оборота"] == "юр. лицо"]

        df_fiz.to_csv("individuals.csv", index=False)
        df_yur.to_csv("legal_entitiesyur.csv", index=False)






