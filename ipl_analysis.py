import pandas as pd
import matplotlib.pyplot as plt
from google.colab import files

# Upload matches.csv
uploaded = files.upload()

# Read data
df = pd.read_csv('matches.csv')

# Win counts
win_counts = df['match_winner'].value_counts()

# Toss impact
toss_win = df[df['toss_winner'] == df['match_winner']].shape[0]
total = df.shape[0]
percentage = (toss_win/total) * 100

# Top 3 teams
print("🏆 TOP 3 WINNING TEAMS:")
print(win_counts.head(3))

# Toss impact
print(f"\n🎯 Toss Impact: {percentage:.1f}% of toss winners won the match")

# KKR analysis
kkr = df[df['match_winner'] == 'KKR']
print(f"\n🟣 KKR Total Wins: {len(kkr)}")

# Bar chart
win_counts.plot(kind='bar', color='royalblue', figsize=(10,5))
plt.title('IPL 2026 Team Win Counts')
plt.xlabel('Team')
plt.ylabel('Wins')
plt.tight_layout()
plt.savefig('ipl_analysis.png')
plt.show()
print("✅ Done!")