import zipfile
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
zip_file = "archive.zip"  
extract_folder = "unzipped_data"
with zipfile.ZipFile(zip_file, 'r') as zip_ref:
    zip_ref.extractall(extract_folder)
csv_file_path = None
for root, dirs, files in os.walk(extract_folder):
    for file in files:
        if file.endswith('.csv'):
            csv_file_path = os.path.join(root, file)
            break

if not csv_file_path:
    print(" No CSV file found in the zip.")
    exit()
df = pd.read_csv(csv_file_path, low_memory=False)
print(f" Loaded: {csv_file_path}")
print(" Columns:", df.columns.tolist())

if 'Start_Time' in df.columns:
    df['Hour'] = pd.to_datetime(df['Start_Time'], errors='coerce').dt.hour
plt.figure(figsize=(18, 12))
sns.set(style="whitegrid")
plt.subplot(2, 2, 1)
if 'Weather_Condition' in df.columns:
    top_weather = df['Weather_Condition'].value_counts().head(10)
    sns.barplot(x=top_weather.values, y=top_weather.index, palette="Blues_d")
    plt.title("Top 10 Weather Conditions in Accidents")
    plt.xlabel("Accident Count")
else:
    plt.text(0.5, 0.5, 'Weather_Condition column not found', ha='center', va='center')
plt.subplot(2, 2, 2)
if 'Severity' in df.columns:
    sns.histplot(df['Severity'], bins=5, color='salmon')
    plt.title("Severity Distribution")
    plt.xlabel("Severity")
    plt.ylabel("Frequency")
else:
    plt.text(0.5, 0.5, 'Severity column not found', ha='center', va='center')
plt.subplot(2, 2, 3)
if 'Hour' in df.columns:
    hour_counts = df['Hour'].value_counts().sort_index()
    sns.barplot(x=hour_counts.index, y=hour_counts.values, palette="Oranges_d")
    plt.title("Accidents by Hour of Day")
    plt.xlabel("Hour")
    plt.ylabel("Number of Accidents")
else:
    plt.text(0.5, 0.5, 'Start_Time or Hour column missing', ha='center', va='center')

plt.tight_layout()
plt.show()
