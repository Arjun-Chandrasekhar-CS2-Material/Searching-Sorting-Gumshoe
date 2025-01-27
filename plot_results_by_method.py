import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read the data from the CSV file
data = pd.read_csv("comparisons.csv")

# Rename columns for clarity
data.columns = ["Method", "Num_Elements", "Comparisons"]

# Determine best, average, and worst case for each combination of Method and Num_Elements
aggregated = data.groupby(["Method", "Num_Elements"]).agg(
    Best_Case=("Comparisons", "min"),
    Average_Case=("Comparisons", "mean"),
    Worst_Case=("Comparisons", "max")
).reset_index()

sns.set()
sns.set_context("poster")

# Create a figure with 5 subplots, one for each method
methods = aggregated["Method"].unique()
fig, axes = plt.subplots(len(methods), 1, figsize=(20, 40), sharex=True)

for ax, method in zip(axes, methods):
    method_data = aggregated[aggregated["Method"] == method]
    sns.lineplot(
        data=method_data,
        x="Num_Elements",
        y="Best_Case",
        label="Best Case",
        ax=ax
    )
    sns.lineplot(
        data=method_data,
        x="Num_Elements",
        y="Average_Case",
        label="Average Case",
        ax=ax
    )
    sns.lineplot(
        data=method_data,
        x="Num_Elements",
        y="Worst_Case",
        label="Worst Case",
        ax=ax
    )
    ax.set_title(f"Method {method}")
    ax.set_xlabel("Number of Elements")
    ax.set_ylabel("Number of Comparisons")
    ax.legend()

# Adjust layout
plt.tight_layout()

# Save the figure as a PDF
plt.savefig("comparisons_by_method.pdf")
