import os
import pandas as pd
import numpy as np

print("Current folder:", os.getcwd())
print("Existing files:", os.listdir('.'))

size_sqft = np.array([1100, 1250, 1450, 1850, 2100, 2400, 2850, 3100, 3400, 3600])
price_lakh = np.array([22, 24, 27, 31, 34, 37, 41, 43, 46, 48])

# dataframe
df = pd.DataFrame({
    'size': size_sqft,
    'price_lakhs': price_lakh
})

print("DataFrame created:")
print(df)

#save with full path
full_path = r"C:\Users\Ragha\Desktop\Fundamentals in AI and ML project code\house-price-predictor.csv"
print(f"Saving to: {full_path}")

try:
    df.to_csv(full_path, index=False)
    print("path save success")
except Exception as e:
    print("save failed", e)

# Verify
if os.path.exists(full_path):
    print("file exists")
    print("Size:", os.path.getsize(full_path), "bytes")
else:
    print("not found")

print("\nall files:")
print(os.listdir('.'))