# **Star Wars Planets Data Engineering Project 🪐**

This project demonstrates a complete data engineering pipeline built using Python. It starts by extracting data from a public API, performs cleaning and transformation, and concludes with data storage and visualization.

### **Project Overview**

The goal of this project is to analyze planet data from the Star Wars universe to determine their "habitability" based on a set of custom criteria. The final output is a CSV file of the processed data and a visualized ranking of the top 10 most habitable planets.

The pipeline follows these steps:

* **Extract**: Fetch planet data from the SWAPI (Star Wars API).  
* **Transform**: Clean the raw data, handle missing values, and calculate a custom habitability score.  
* **Load**: Save the final DataFrame to a CSV file and a visualization to a PNG image.

### **Key Features**

* **API Data Ingestion**: Uses the requests library to connect to an external API and retrieve data.  
* **Data Cleaning with Pandas**: Handles real-world data issues, such as converting data types and imputing missing values with the median.  
* **Custom Data Transformation**: Implements a custom function to apply business logic and calculate a weighted "habitability score" for each planet.  
* **Data Visualization**: Generates a professional, space-themed bar chart using matplotlib to present the final analysis.  
* **Automated Workflow**: The script runs from start to finish, producing both a data file and a graphical output.

### **Habitability Score Logic**

The core of the project is the habitability\_score function, which assigns points to a planet based on criteria relevant to habitability. The score is a sum of bonuses for various attributes:

def habitability\_score(df: pd.DataFrame,  
                          climate\_bonus: float \= 250.0,  
                          terrain\_bonus: float \= 200.0,  
                          water\_bonus: float \= 300.0,  
                          gravity\_bonus: float \= 200.0,  
                          diameter\_bonus: float \= 150.0,  
                          rotation\_bonus: float \= 50.0,  
                          orbital\_bonus: float \= 50.0,  
                          population\_weight: float \= 50.0):  
    \# ... (code for score calculation)

The final score is a weighted combination of:

* **Earth-like Rotation and Orbital Periods**: Points are awarded for periods similar to Earth's day and year.  
* **Favorable Physical Attributes**: Bonuses for a habitable diameter range, standard gravity, and significant surface water.  
* **Desirable Environment**: Points for climates like temperate and tropical and terrains like plains, forests, and grasslands.  
* **Population**: A logarithmically weighted population score to account for existing life without disproportionately penalizing less populated planets.

### **Outputs**

The script generates two main outputs upon successful execution:

1. **planets\_with\_scores.csv**: A CSV file containing all planet data, including the newly calculated score column.  
2. **top\_10\_planets\_score.png**: A bar chart visualizing the top 10 most habitable planets based on their score. The plot is styled with a dark background and a star effect to match the theme.

### **How to Run the Project**

To run this project, you need to have Python installed.

1. **Clone the repository:**  
   git clone \[https://github.com/your-username/your-repo-name.git\](https://github.com/your-username/your-repo-name.git)  
   cd your-repo-name

2. **Install dependencies:**  
   pip install pandas requests matplotlib numpy

3. **Run the script:**  
   python main.py

The script will print the top 10 planets to your console and save the output files (planets\_with\_scores.csv and top\_10\_planets\_score.png) in the project directory.