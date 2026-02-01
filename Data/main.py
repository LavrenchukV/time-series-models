# %%
# %%
# %%
import pandas as pd
import matplotlib.pyplot as plt

# Paths
input_path = r"C:\Users\lavre\OneDrive\Рабочий стол\Time Series\Data\sales_data.csv"
output_path = r"C:\Users\lavre\OneDrive\Рабочий стол\Time Series\Data\cleaned_monthly_sales_data.csv"

# Load dataset with index_col=0 to use the first column as index
data = pd.read_csv(input_path, index_col=0)

# Inspect
print(data.head())
print(data.describe())
print(data.isnull().sum())

# Convert index to datetime
data.index = pd.to_datetime(data.index)

# Monthly resample (month start)
monthly_data = data.resample('MS').sum()

# Plot
plt.figure(figsize=(12, 6))
plt.plot(monthly_data.index, monthly_data['values'], marker='o')
plt.title('Monthly Sales Data')
plt.xlabel('Date')
plt.ylabel('Sales')
plt.grid(True)
plt.tight_layout()
plt.show()

# Save
monthly_data.to_csv(output_path)
print(f"Saved cleaned monthly data to:\n{output_path}")

