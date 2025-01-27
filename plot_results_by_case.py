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

# Create a figure with 3 subplots
fig, axes = plt.subplots(3, 1, figsize=(20, 40), sharey=True)
case_types = ["Best_Case", "Average_Case", "Worst_Case"]
plot_titles = ["Best Case", "Average Case", "Worst Case"]

# Define color palette for the methods
#palette = sns.color_palette("tab10", len(aggregated["Method"].unique()))
sns.set()
sns.set_context("poster")

for ax, case, title in zip(axes, case_types, plot_titles):
    # Plot each method as a line plot
    sns.lineplot(
        data=aggregated, 
        x="Num_Elements", 
        y=case, 
        hue="Method", 
        ax=ax, 
        palette=palette
    )
    ax.set_title(title)
    ax.set_xlabel("Number of Elements")
    ax.set_ylabel("Number of Comparisons")
    ax.legend(title="Method")

# Adjust layout
plt.tight_layout()

# Save the figure as a PDF
plt.savefig("comparisons_by_case.pdf")
