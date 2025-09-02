import requests
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# --- DATA RETRIEVAL ---
# Define the API endpoint URL for Star Wars planets
url = "https://swapi.info/api/planets"
try:
    # Send a GET request to the API and check for a successful response
    response = requests.get(url)
    response.raise_for_status()  # This will raise an HTTPError for bad responses (4xx or 5xx)
    data = response.json()       # Parse the JSON response into a Python dictionary
except requests.exceptions.RequestException as e:
    print(f"Error fetching data: {e}")
# --- DATA CLEANING AND PREPARATION ---
# Convert the fetched data into a pandas DataFrame for easier manipulation
df = pd.DataFrame(data)

# Define columns that should be treated as numerical values
numerical_columns = ['rotation_period', 'orbital_period', 'diameter', 'surface_water', 'population']

# Clean numerical columns by replacing 'unknown' with NaN and converting to numeric type
for col in numerical_columns:
    df[col] = df[col].replace('unknown', np.nan)
    df[col] = pd.to_numeric(df[col])

# Fill missing numerical values with the median of their respective columns
# The median is used to avoid skewing the data with outliers.
for col in numerical_columns:
    median_value = df[col].median().round()
    df[col] = df[col].fillna(median_value)

# Drop irrelevant columns that aren't needed for the habitability score or visualization
df = df.drop(columns=['residents', 'films', 'created', 'edited', 'url'])

# Remove the planet with the name 'unknown' to ensure all planets have a name
df = df[df['name'] != 'unknown']

# Reset the DataFrame index after cleaning and set it to start from 1
df = df.reset_index(drop=True)
df.index = df.index + 1


# --- HABITABILITY SCORE CALCULATION ---
def habitability_score(df: pd.DataFrame,
                       climate_bonus: float = 250.0,
                       terrain_bonus: float = 200.0,
                       water_bonus: float = 300.0,
                       gravity_bonus: float = 200.0,
                       diameter_bonus: float = 150.0,
                       rotation_bonus: float = 50.0,
                       orbital_bonus: float = 50.0,
                       population_weight: float = 50.0):

    # Initialize the score column with zeros
    df['score'] = 0

    # Assign points based on specific criteria
    # Points for a rotation period similar to Earth's (20-30 hours)
    df.loc[(df['rotation_period'] >= 20) & (df['rotation_period'] <= 30), 'score'] += rotation_bonus
    # Points for an orbital period similar to Earth's (300-400 days)
    df.loc[(df['orbital_period'] >= 300) & (df['orbital_period'] <= 400), 'score'] += orbital_bonus
    # Points for a diameter within a habitable range
    df.loc[(df['diameter'] >= 8000) & (df['diameter'] <= 24000), 'score'] += diameter_bonus
    # Points for desirable terrains
    df.loc[df['terrain'].str.contains('plains|forests|grasslands'), 'score'] += terrain_bonus
    # Points for desirable climates
    df.loc[df['climate'].str.contains('temperate|tropical'), 'score'] += climate_bonus
    # Points for a gravity similar to Earth's
    df.loc[df['gravity'] == '1 standard', 'score'] += gravity_bonus
    # Points for a significant amount of surface water
    df.loc[df['surface_water'] > 10, 'score'] += water_bonus
    # Add a logarithmically-weighted population score to prevent population from dominating
    df['score'] += np.log10(df['population'].astype(float).fillna(0) + 1) * population_weight
    df['score'] = df['score'].round(2)
    return df


# Calculate the habitability scores for all planets
df_with_scores = habitability_score(df)
print(df_with_scores)

# ---DATA EXPORT AND VISUALIZATION---
# Save the complete DataFrame with scores to a CSV file
df_with_scores.to_csv('planets_with_scores.csv', index=False)

# Rank the planets by their score in descending order
df_ranked = df_with_scores.sort_values(by='score', ascending=False, ignore_index=True)
df_ranked.index = df_ranked.index + 1
print("\n--- Top 10 Most habitable Planets ---")
print(df_ranked[['name', 'score']].head(10))

# Get the top 10 planets for visualization
df_top_10 = df_ranked.head(10)

# Create a bar chart to visualize the top 10 planets
plt.style.use('dark_background')  # Use a dark background for a "space" theme
plt.figure(figsize=(12, 6))

# Add a starry background effect with random points
num_stars = 500
star_x = np.random.uniform(-0.5, len(df_top_10) - 0.5, num_stars)
star_y = np.random.uniform(0, max(df_top_10['score']) * 1.1, num_stars)
plt.scatter(star_x, star_y, s=1, color='grey', alpha=0.8, label='_nolegend_')

# Define a color palette for the bars
galaxy_colors = ['#000033', '#1a004d', '#330066', '#4d0080', '#660099', '#8000b3', '#9900cc', '#b300e6', '#cc00ff', '#e600ff']
# Plot the bar chart with the defined colors
plt.bar(df_top_10['name'], df_top_10['score'], color=galaxy_colors)

# Set labels and title with white color for contrast
plt.xlabel('Planet Name', color='white', fontsize=12)
plt.ylabel('Habitability Score', color='white', fontsize=12)
plt.title("A HoloNet Report: Most Habitable Worlds", color='white', fontsize=16)
# Rotate x-axis labels for better readability
plt.xticks(rotation=45, ha='right', color='white')
plt.yticks(color='white')
# Add a horizontal grid for easier comparison of scores
plt.grid(axis='y', linestyle='--', alpha=0.3)
plt.tight_layout()  # Adjust layout to prevent labels from being cut off

# Save the plot to a file
plt.savefig('top_10_planets_score.png')
print("\nPlot saved to 'top_10_planets_score.png'")
