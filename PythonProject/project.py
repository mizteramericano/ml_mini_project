import pandas as pd
import statistics

# ให้ load file csv จาก kaggle ก่อน แล้วลากมาใส่ในโฟลเดอรืโปรเจคถ้าทำใน pycharm
file_path = "world_tourism_economy_data.csv"

# Load the CSV file into a DataFrame
try:
    df = pd.read_csv(file_path)
    print("DataFrame:")
    print(df)
except FileNotFoundError:
    print(f"Error: File '{file_path}' not found.")
except Exception as e:
    print(f"An error occurred: {e}")
print("count old row = ",len(df)) # 6650

# ทำการ clean data ด้วยการลบ row นั้นทิ้งไป (ยังไม่แยก target และ features ออกมา)
# new_df = df.dropna()
# print("process after")
# print(new_df.to_string())
# print("count new row = ",len(new_df)) #1608

# ori = len(df)
# cleaned = len(new_df)
# removed = ori-cleaned
# print("Number of rows removed = ", removed) # 5042
# print("removed(%) = " , (removed/ori) * 100 ) # เอาออกไปประมาณ 75.81954887218045 %

# -------- แยก target และ features -------- (แยก target และ features ออกมาแล้ว)
target = "inflation" # ตั้ง target ก่อน

y = df[target] # ให้ y = target
X = df.drop(columns=[target]) # ให้ X = features (ทุก column ยกเว้น target)

print("\nTarget (y):")
print(y.head())
# print("ขนาด = " , len(y))

print("\nFeatures (X):")
print(X.head())
# print("ขนาด = " , len(X))

# clean target ด้วยการตัด row ว่างออกไป
new_target = df.dropna(subset=["inflation"])
print("\nNew target (y):",new_target["inflation"])
print(new_target["inflation"].head(100))
print("Total missing values in target =", new_target["inflation"].isnull().sum())

print("\n")
# clean features ด้วยการคำนวณแบบ Median
X = X.fillna(X.median(numeric_only=True))
print(X.head(20))
print("Total missing values in X =\n", X.isnull().sum()) # ดูว่ามี missing data อยู่ป่าว




