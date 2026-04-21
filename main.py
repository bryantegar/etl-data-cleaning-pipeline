import pandas as pd
from sqlalchemy import create_engine
from datetime import datetime
import json
import os

class Solution():

    def execute(self):
        df = pd.read_csv('source/scrap.csv')

        df_clean = df.drop_duplicates(subset=['ids'], keep='first')
        df_reject = df[df.duplicated(subset=['ids'], keep='first')]

        df_clean.loc[:, 'names'] = df_clean['names'].str.upper()
        
        db_host = os.getenv("DB_HOST", "localhost")

        engine = create_engine(
            f'postgresql://postgres:postgres@{db_host}:5432/belajar_sql'
        )

        df_clean.to_sql('data', engine, if_exists='replace', index=False)
        df_reject.to_sql('data_reject', engine, if_exists='replace', index=False)

        os.makedirs('target', exist_ok=True)

        now = datetime.now().strftime('%Y%m%d%H%M%S')

        df_reject.to_csv(f'target/data_reject_{now}.csv', index=False)

        output = {
            "row_count": len(df_clean),
            "data": df_clean.to_dict(orient='records')
        }

        with open(f'target/data_{now}.json', 'w') as f:
            json.dump(output, f, indent=4)

        print("✅ SUCCESS!")
        
if __name__ == "__main__":
    _ = Solution().execute()