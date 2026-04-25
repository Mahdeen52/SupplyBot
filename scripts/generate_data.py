import numpy as np
import pandas as pd

dates=pd.date_range(start='2020-01-01', end='2024-12-31', periods=1200)
values=np.random.randint(100,2000,size=1200)

df=pd.DataFrame({"ds": dates, "y":values})
df['ds'] = df['ds'].dt.strftime('%Y-%m-%d')
df.to_csv("data/sample_sales.csv", index=False)
df.head()