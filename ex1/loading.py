import sys
import importlib.util
from importlib.metadata import version
from typing import Any

REQUIRED_PACKAGES = ["pandas", "numpy", "matplotlib"]


def check_dependencies() -> list[str]:
    missing_packages: list[str] = []

    for package in REQUIRED_PACKAGES:
        if importlib.util.find_spec(package) is None:
            missing_packages.append(package)

    return missing_packages


def show_versions() -> None:
    print("Checking dependencies:")

    for package in REQUIRED_PACKAGES:
        print(f"[OK] {package} ({version(package)})")


def generate_matrix_data(np: Any) -> Any:
    return np.random.randint(1, 100, 1000)


def analyze_data(data: Any, pd: Any) -> Any:
    df = pd.DataFrame({"Energy": data})

    print("\nAnalyzing Matrix data...")
    print(f"Processing {len(df)} data points...")

    print(f"Average Energy: {df['Energy'].mean():.2f}")
    print(f"Maximum Energy: {df['Energy'].max()}")
    print(f"Minimum Energy: {df['Energy'].min()}")

    return df


def create_visualization(df: Any, plt: Any) -> None:
    print("Generating visualization...")

    plt.figure(figsize=(10, 5))
    plt.plot(df["Energy"])
    plt.title("Matrix Energy Levels")
    plt.xlabel("Data Point")
    plt.ylabel("Energy")

    plt.savefig("matrix_analysis.png")
    plt.close()

    print("Results saved to: matrix_analysis.png")


def main() -> None:
    print("LOADING STATUS: Loading programs...")

    missing = check_dependencies()

    if missing:
        print("\n[ERROR] Missing dependencies:")
        for package in missing:
            print(f"- {package}")

        print("\nInstall with:")
        print("pip install -r requirements.txt")
        print("or")
        print("poetry install")
        sys.exit(1)

    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt

    show_versions()

    data = generate_matrix_data(np)
    df = analyze_data(data, pd)
    create_visualization(df, plt)

    print("\nAnalysis complete!")


if __name__ == "__main__":
    main()
