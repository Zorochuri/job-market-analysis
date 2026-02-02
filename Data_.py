import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Create results directory
results_dir = Path("result")
results_dir.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv("linkedin_jobs_analysis.csv")

# Quick look
print(df.head())
print(df.info())

# Clean column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Example: Count jobs by location
location_counts = df['location'].value_counts().head(10)
print(location_counts)

# Plot top 10 locations
plt.figure(figsize=(10,6))
sns.barplot(x=location_counts.values, y=location_counts.index, palette="viridis")
plt.title("Top 10 Job Locations in India")
plt.xlabel("Number of Postings")
plt.ylabel("Location")
plt.tight_layout()
plt.savefig(results_dir / "top_locations.png")
plt.close()

# Example: Skills frequency (if skills column exists)
if 'skills' in df.columns:
    skills_series = df['skills'].dropna().str.split(',')
    all_skills = [skill.strip().lower() for sublist in skills_series for skill in sublist]
    skill_counts = pd.Series(all_skills).value_counts().head(10)
    print(skill_counts)

    # Plot top skills
    plt.figure(figsize=(10,6))
    sns.barplot(x=skill_counts.values, y=skill_counts.index, palette="magma")
    plt.title("Top 10 Skills in Job Postings")
    plt.xlabel("Frequency")
    plt.ylabel("Skill")
    plt.tight_layout()
    plt.savefig(results_dir / "top_skills.png")
    plt.close()
    

# from sqlalchemy import create_engine

# # Connect to MySQL (replace with your credentials)
# engine = create_engine("mysql+mysqlconnector://root:HPDell%40123@localhost:3306/job_market")
# # Store DataFrame into SQL table
# df.to_sql('job_postings', con=engine, if_exists='append', index=False)

# print("Data imported successfully into SQL!")