import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

file_path = "car_sales_data.csv"
df = pd.read_csv(file_path)

print("Kolom tersedia:", df.columns.tolist())

for c in ["Price", "Mileage", "Engine size", "Year of manufacture"]:
    if c in df.columns:
        df[c] = pd.to_numeric(df[c], errors="coerce")

brand_count = df["Manufacturer"].value_counts().head(8)
plt.figure(figsize=(9,5))
sns.barplot(y=brand_count.index, x=brand_count.values, palette="viridis")
plt.title("Top 8 Manufacturers - Number of Cars Listed")
plt.xlabel("Number of Cars")
plt.ylabel("Manufacturer")
plt.tight_layout()
plt.savefig("a_bar_brand_count.png")
plt.close()

brand_price = df.groupby("Manufacturer")["Price"].mean().sort_values(ascending=False).head(6)
plt.figure(figsize=(7,7))
plt.pie(brand_price, labels=brand_price.index, autopct="%.1f%%", startangle=90)
plt.title("Market Share by Average Price (Top 6 Manufacturers)")
plt.tight_layout()
plt.savefig("b_pie_brand_price.png")
plt.close()

plt.figure(figsize=(8,5))
sns.histplot(df["Price"], bins=30, color="coral", kde=True)
plt.title("Distribution of Car Prices")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("c_hist_price.png")
plt.close()

plt.figure(figsize=(8,6))
sns.scatterplot(data=df, x="Mileage", y="Price", hue="Manufacturer", alpha=0.7)
plt.title("Relationship between Mileage & Price")
plt.xlabel("Mileage")
plt.ylabel("Price")
plt.tight_layout()
plt.savefig("d_scatter_mileage_price.png")
plt.close()

top6 = df["Manufacturer"].value_counts().head(6).index
plt.figure(figsize=(10,6))
sns.boxplot(data=df[df["Manufacturer"].isin(top6)], x="Manufacturer", y="Price", palette="Set2")
plt.title("Car Price Distribution by Manufacturer (Top 6)")
plt.xlabel("Manufacturer")
plt.ylabel("Price")
plt.tight_layout()
plt.savefig("e_box_price_brand.png")
plt.close()

print("Semua grafik berhasil dibuat dan disimpan.")