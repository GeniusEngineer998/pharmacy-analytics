"""Rebuild the whole Pharmacy Chain Analytics project end to end.

All data is synthetic (fictional pharmacy chain, 2025), fixed seed.
Author: Mahmoud.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
STEPS = ["generate_data.py", "analysis.py", "build_charts.py", "build_excel.py",
         "build_dashboard.py", "build_sql.py", "build_powerbi.py", "build_report.py"]


def main():
    for step in STEPS:
        print(f"\n=== {step} ===")
        subprocess.run([sys.executable, os.path.join(ROOT, "src", step)],
                       check=True, cwd=ROOT)
    print("\nDone. Dashboard: dashboard/index.html · Report: reports/pharmacy_analytics_report.md")


if __name__ == "__main__":
    main()
