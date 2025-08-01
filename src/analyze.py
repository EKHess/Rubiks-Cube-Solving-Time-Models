from util.models import exponential_model, logarithmic_model, inverse_model
from util.model_data import model_exp_data
import pandas as pd
from matplotlib import pyplot as plt
from glob import glob

# -------- Import Data ------------
# Get all CSV file paths (change the path pattern as needed)
csv_files = sorted(glob("../data/*.csv"))
# print(csv_files)
# Get all the filenames of each data, sans the path and .csv extension
filenames = [f.split("/")[2].split(".")[0] for f in csv_files]
# print(filenames)

# Dictionary to store x and y values
data_sets = {}

for i, file in enumerate(csv_files):
    data_name = file.split(".")[0]
    df = pd.read_csv(file, header=None)
    year = df[0].values
    solve_time = df[1].values
    data_sets[f'{filenames[i]}'] = {'year': year, 'solve_time': solve_time}

# Fit a model to the data
x = data_sets['top100_average']['year']
y = data_sets['top100_average']['solve_time']
x_model, y_model, params = model_exp_data(x, y, guess=[6,0.1,2017])
a, b, c = params[0], params[1], params[2]

# --------- Make plot ------------
plt.title("Solving Time vs. Year")
# Plot data
# plt.plot(data_sets['no1_average']['year'], data_sets['no1_average']['solve_time'], label="no1 average")
# plt.plot(data_sets['no1_single']['year'], data_sets['no1_single']['solve_time'], label="no1 single")
# plt.plot(data_sets['top10_average']['year'], data_sets['top10_average']['solve_time'], label="top10 average")
# plt.plot(data_sets['top10_single']['year'], data_sets['top10_single']['solve_time'], label="top10 single")
plt.plot(data_sets['top100_average']['year'], data_sets['top100_average']['solve_time'], "-o", label="top100 average")
# plt.plot(data_sets['top100_single']['year'], data_sets['top100_single']['solve_time'], label="top100 single")

# Plot the model fitting results
plt.plot(x_model, y_model, label=f"exp:\na={a:.3e},\nb={b:.3e},\nc={c:.3e}", linewidth=5.0, alpha=0.7)

plt.xlabel("Year")
plt.ylabel("Solving Time")
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()

plt.savefig("plot.png", dpi=300, bbox_inches="tight")

