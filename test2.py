import pandas as pd

df = pd.read_csv('danh_sach_hoi_sinh_vien.csv', encoding='utf-8',index_col=0)
new_df = df[['Thành phố', 'Chi hội', 'SIVINET', 'Active']].head(1) 
print(new_df.iloc[0])

ticket