import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")

print("Raw columns:", list(df.columns))

df.columns = df.columns.astype(str).str.strip().str.lower()
print("Normalized columns:", list(df.columns))

if "category" not in df.columns and len(df.columns) > 0:
    df = df.rename(columns={df.columns[0]: "category"})
if "value" not in df.columns:

    num_cols = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])]
    if num_cols:
        df = df.rename(columns={num_cols[0]: "value"})

print("Final columns used:", list(df.columns))
print("\nPreview:\n", df.head(), "\n")

ax = df.plot(x="category", y="value", kind="bar")
ax.set_title("Category values")
plt.tight_layout()
plt.savefig("chart.png")
print("Saved figure -> chart.png")
