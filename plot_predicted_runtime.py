import sys
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

def get_complexity_function(complexity, n_values):
    if complexity == "1":
        return np.ones_like(n_values).reshape(-1, 1)
    elif complexity == "logn":
        return np.log2(n_values).reshape(-1, 1)
    elif complexity == "n":
        return n_values.reshape(-1, 1)
    elif complexity == "nlogn":
        return (n_values * np.log2(n_values)).reshape(-1, 1)
    elif complexity == "n2":
        return (n_values ** 2).reshape(-1, 1)
    else:
        raise ValueError("Invalid complexity function")

def main():
    if len(sys.argv) != 4:
        print("Usage: script.py <method> <case> <complexity>")
        sys.exit(1)

    method = sys.argv[1]
    case = sys.argv[2]
    complexity = sys.argv[3]

    valid_methods = {"method1", "method2", "method3", "method4", "method5"}
    valid_cases = {"best", "average", "worst"}
    valid_complexities = {"1", "logn", "n", "nlogn", "n2"}
    complexity_labels = {"1": "O(1)", "logn": "O(logn)", "n": "O(n)", "nlogn": "O(nlogn)", "n2": "O(n2)"}

    if method not in valid_methods or case not in valid_cases or complexity not in valid_complexities:
        print("Invalid arguments. Please check the method, case, and complexity values.")
        sys.exit(1)

    # Read CSV file
    df = pd.read_csv("comparisons.csv", skipinitialspace=True)
    df = df[df["Method"] == int(method.strip("method"))]
    
    if df.empty:
        print(f"No data found for method {method}")
        sys.exit(1)
    
    # Group by number of elements and get min, mean, max comparisons
    grouped = df.groupby("Number of Elements")["Comparisons"]
    if case == "best":
        y_values = grouped.min()
    elif case == "average":
        y_values = grouped.mean()
    elif case == "worst":
        y_values = grouped.max()
    
    x_values = np.array(y_values.index).reshape(-1, 1)
    y_values = np.array(y_values)
    
    # Get complexity function values
    x_transformed = get_complexity_function(complexity, x_values.flatten())
    
    # Perform linear regression without a constant term
    model = LinearRegression(fit_intercept=False)
    model.fit(x_transformed, y_values)
    
    # Generate smooth curve for best-fit line
    x_smooth = np.linspace(x_values.min(), x_values.max(), 300).reshape(-1, 1)
    x_smooth_transformed = get_complexity_function(complexity, x_smooth.flatten())
    y_smooth = model.predict(x_smooth_transformed)
    
    # Create plot using seaborn
    sns.set_theme()
    sns.set_context("talk")
    plt.figure(figsize=(8, 6))
    sns.scatterplot(x=x_values.flatten(), y=y_values, label=f"Actual {case}-case", color='blue')
    sns.lineplot(x=x_smooth.flatten(), y=y_smooth, label=f"Best fit: {complexity_labels[complexity]}", color='red')
    
    plt.xlabel("Number of Elements")
    plt.ylabel("Comparisons")
    plt.title(f"{method} - {case}-case Complexity Analysis")
    plt.legend()
    #plt.grid()
    
    # Save plot to file
    filename = f"{method}-{case}-{complexity_labels[complexity]}.pdf"
    plt.savefig(filename)
    print(f"Plot saved as {filename}")

if __name__ == "__main__":
    main()
