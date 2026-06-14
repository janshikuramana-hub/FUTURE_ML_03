import pandas as pd

# Load resumes
df = pd.read_csv("resumes.csv")

# Job role skills
required_skills = ["Python", "Machine Learning"]

# Calculate score
scores = []

for skills in df["Skills"]:
    count = 0
    for skill in required_skills:
        if skill.lower() in skills.lower():
            count += 1
    scores.append(count)

df["Score"] = scores

# Rank candidates
df = df.sort_values(by="Score", ascending=False)

print("Candidate Ranking:")
print(df[["Name", "Score"]])