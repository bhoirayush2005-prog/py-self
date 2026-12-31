
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("iris.csv")

print(df.head())
print(df.shape)
print(df.columns)


sepal_array = np.array(df["sepal_length"])

print("First five elements:")
print(sepal_array[:5])

print("Shape:")
print(sepal_array.shape)



filtered_data = df[df["petal_length"] > 4.5]

print("Filtered records:")
print(filtered_data)

species_count = filtered_data["species"].value_counts()

print("Species count:")
print(species_count)



numerical_data = df[
    ["sepal_length", "sepal_width",
     "petal_length", "petal_width"]
]

mean_values = np.mean(numerical_data, axis=0)
median_values = np.median(numerical_data, axis=0)
std_values = np.std(numerical_data, axis=0)

stats = pd.DataFrame({
    "Mean": mean_values,
    "Median": median_values,
    "Standard Deviation": std_values
}, index=numerical_data.columns)

print(stats)



grouped = df.groupby("species")

species_avg = grouped[
    ["sepal_length", "sepal_width",
     "petal_length", "petal_width"]
].mean()

print("Species-wise average:")
print(species_avg)

highest_species = species_avg["petal_length"].idxmax()

print("Highest average petal length:", highest_species)



petal_avg = df.groupby("species")["petal_length"].mean()

plt.bar(
    petal_avg.index,
    petal_avg.values,
    color=["red", "green", "blue"]
)

plt.title("Average Petal Length of Iris Species")
plt.xlabel("Species")
plt.ylabel("Average Petal Length")

plt.show()
