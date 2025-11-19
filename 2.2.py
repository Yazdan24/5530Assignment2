import pandas as pd

# Load the diabetes dataset
df = pd.read_csv(r'C:\Users\Yazda\myworkspace\Assignment2\diabetes.csv')

# Show first 5 rows
print("First 5 rows:")
print(df.head())

# Show summary statistics
print("\nSummary statistics:")
print(df.describe())
import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# STEP 2: Take sample of 25 with seed
# ---------------------------------------------------------

np.random.seed(42)  # set seed

sample_25 = df.sample(n=25, random_state=42)

# Sample statistics
sample_mean_glucose = sample_25['Glucose'].mean()
sample_max_glucose = sample_25['Glucose'].max()

# Population statistics
pop_mean_glucose = df['Glucose'].mean()
pop_max_glucose = df['Glucose'].max()

print("\nSample Mean Glucose:", sample_mean_glucose)
print("Population Mean Glucose:", pop_mean_glucose)

print("\nSample Max Glucose:", sample_max_glucose)
print("Population Max Glucose:", pop_max_glucose)


# ---------------------------------------------------------
# CHARTS FOR COMPARISON
# ---------------------------------------------------------

labels = ['Sample Mean', 'Population Mean']
values = [sample_mean_glucose, pop_mean_glucose]

plt.figure(figsize=(6,4))
plt.bar(labels, values, color=['orange','blue'])
plt.title('Mean Glucose: Sample vs Population')
plt.ylabel('Glucose Level')
plt.show()


labels2 = ['Sample Max', 'Population Max']
values2 = [sample_max_glucose, pop_max_glucose]

plt.figure(figsize=(6,4))
plt.bar(labels2, values2, color=['green','red'])
plt.title('Max Glucose: Sample vs Population')
plt.ylabel('Glucose Level')
plt.show()


# ---------------------------------------------------------
# STEP 3: 98th percentile of BMI (sample vs population)
# ---------------------------------------------------------

sample_98_bmi = sample_25['BMI'].quantile(0.98)
pop_98_bmi = df['BMI'].quantile(0.98)

print("\n98th Percentile BMI (Sample):", sample_98_bmi)
print("98th Percentile BMI (Population):", pop_98_bmi)

# Chart for comparison
labels3 = ['Sample BMI 98th %', 'Population BMI 98th %']
values3 = [sample_98_bmi, pop_98_bmi]

plt.figure(figsize=(6,4))
plt.bar(labels3, values3, color=['purple','cyan'])
plt.title('98th Percentile of BMI: Sample vs Population')
plt.ylabel('BMI')
plt.show()

# ---------------------------------------------------------
# STEP 4: Bootstrap (500 samples, size 150)
# ---------------------------------------------------------

bootstrap_means = []
bootstrap_stds = []
bootstrap_p98 = []

for i in range(500):
    boot_sample = df.sample(n=150, replace=True)
    
    bp = boot_sample['BloodPressure']
    
    bootstrap_means.append(bp.mean())
    bootstrap_stds.append(bp.std())
    bootstrap_p98.append(bp.quantile(0.98))

# Average bootstrap results
avg_boot_mean = np.mean(bootstrap_means)
avg_boot_std = np.mean(bootstrap_stds)
avg_boot_p98 = np.mean(bootstrap_p98)

# Population values
pop_bp_mean = df['BloodPressure'].mean()
pop_bp_std = df['BloodPressure'].std()
pop_bp_p98 = df['BloodPressure'].quantile(0.98)

print("\nBootstrap Mean (avg):", avg_boot_mean)
print("Population Mean:", pop_bp_mean)

print("\nBootstrap Std (avg):", avg_boot_std)
print("Population Std:", pop_bp_std)

print("\nBootstrap 98th Percentile (avg):", avg_boot_p98)
print("Population 98th Percentile:", pop_bp_p98)


# ---------------------------------------------------------
# Charts for comparison
# ---------------------------------------------------------

# Mean comparison chart
plt.figure(figsize=(6,4))
plt.bar(['Bootstrap Mean','Population Mean'], [avg_boot_mean, pop_bp_mean], color=['orange','blue'])
plt.title('BloodPressure Mean: Bootstrap vs Population')
plt.ylabel('Blood Pressure')
plt.show()

# Std comparison chart
plt.figure(figsize=(6,4))
plt.bar(['Bootstrap Std','Population Std'], [avg_boot_std, pop_bp_std], color=['green','red'])
plt.title('BloodPressure Std: Bootstrap vs Population')
plt.ylabel('Blood Pressure')
plt.show()

# Percentile comparison chart
plt.figure(figsize=(6,4))
plt.bar(['Bootstrap 98th %','Population 98th %'], [avg_boot_p98, pop_bp_p98], color=['purple','cyan'])
plt.title('BloodPressure 98th Percentile: Bootstrap vs Population')
plt.ylabel('Blood Pressure')
plt.show()
