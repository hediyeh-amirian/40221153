import pandas as pd

# مسیر دقیق فایل CSV
file_path = r"C:/Users/Hedye/Desktop/Search Engine/data/pubmed.csv"

# خوندن CSV
try:
    df = pd.read_csv(file_path)
except FileNotFoundError:
    print(f"فایل پیدا نشد! مسیر را بررسی کن: {file_path}")
    exit()

# نمایش ۵ رکورد اول
print("5 record aval data")
print(df.head())

# نمایش اسم ستون‌ها
print("\nsetoonhaye data")
print(df.columns)

