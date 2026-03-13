# System Setup and Execution Instructions

This guide provides step-by-step instructions to replicate Phase 1 of the Smart Insulin Cooling Device project, which includes running the thermal simulation and validating the baseline Machine Learning model.

## Prerequisites
To run this project, you must have the following installed on your system:
* MATLAB (R2021a or newer recommended)
* Python 3.8+
* Jupyter Notebook

## Step 1: Running the MATLAB Thermal Simulation
[cite_start]The MATLAB script simulates the thermal dynamics of the Peltier cooling chamber and the battery discharge over a 180-minute window[cite: 28].

1. Open MATLAB.
2. [cite_start]Navigate to the `src/` directory in this repository[cite: 6].
3. Open the file named `Insulinpeltier_proj.m`.
4. Click Run.
5. [cite_start]The script will generate three plot windows: Chamber Temperature, Ambient Temperature, and Battery Discharge[cite: 262, 263, 264].
6. [cite_start]It will automatically create a dataset file named `insulin_data_fullrange.csv`[cite: 265]. [cite_start]Move this file into the `docs/` folder if it is not already there[cite: 6].

## Step 2: Setting Up the Python Environment
Before running the machine learning model, you must install the required Python dependencies.

1. Open your Terminal or Command Prompt.
2. Navigate to the root folder of this repository.
3. [cite_start]Install the required packages using the `requirements.txt` file[cite: 6]:
   `pip install -r requirements.txt`

## Step 3: Executing the AI Prediction Model
[cite_start]The Jupyter Notebook contains the baseline Linear Regression model used to predict chamber temperatures and trigger safety alerts[cite: 172].

1. In your Terminal, start the Jupyter environment:
   `jupyter notebook`
2. [cite_start]In the browser window, navigate to the `src/` folder and open `Peltier_ML_Baseline.ipynb`[cite: 6].
3. Ensure the `insulin_data_fullrange.csv` dataset is in the same directory.
4. Click Kernel > Restart & Run All.