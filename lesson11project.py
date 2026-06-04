import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load the dataset
data = pd.read_csv('FuelConsumption (1).csv')

# Set the theme to white
sns.set_theme(style="white")

# Create the count plot
plt.figure(figsize=(10, 6))
ax = sns.countplot(
    data=data,
    x='FUELTYPE',
    palette='pastel',  # You can change the palette as needed
)

# Customize the plot
plt.title('Count of Vehicles by Fuel Type', fontsize=16)
plt.xlabel('Fuel Type', fontsize=14)
plt.ylabel('Count', fontsize=14)
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Remove spines
sns.despine()

# Show the plot
plt.tight_layout()
plt.show()