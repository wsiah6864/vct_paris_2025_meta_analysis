#  Valorant Champions Tour Paris 2025: Tactical Meta Analysis

##  Project Overview
This data science project explores the tactical landscape and agent ecosystem of the Valorant Champions Tour (VCT) Paris 2025. By analyzing match data, map geometries, and agent utilization rates, this exploratory data analysis (EDA) uncovers the statistical realities behind professional drafting strategies and how the world champions, NRG, innovated to secure the title.

##  Key Actionable Insights

* **Structural Biases Dictate Pacing:** Map geometry directly influences win conditions. Open or three-site layouts (like Abyss and Haven) inherently stretch defenses and favor attackers (approaching a 60% T-sided win rate). 
* **The "Map Pick Advantage" is a Statistical Trap:** Counter-intuitively, teams lost their own map picks 52.8% of the time. At the highest tier of play, rigorous preparation and "anti-stratting" completely neutralize the supposed advantage of choosing the battleground.
* **A Top-Heavy Agent Ecosystem:** The professional meta is ruthlessly efficient. Utility-heavy controllers like *Omen* are mandatory universal cornerstones, while strictly selfish duelists see a 0% pick rate.
* **Player Identity Over Meta Strictness (The NRG Formula):** The world champions, NRG, secured their title not by strictly adhering to the global consensus, but by drafting around their players' individual mechanical identities. They heavily over-indexed on off-meta agents like *Harbor* (capitalizing on s0m's world-class proficiency) and built oppressive *Sova/Odin* synergies to accommodate the tournament MVP, brawk.

##  Visual Highlights

### The Map Pick Paradox
<img width="695" height="525" alt="image" src="https://github.com/user-attachments/assets/637dc703-5736-4973-b668-031fb6992064" />


### The Paris 2025 Agent Meta
<img width="1307" height="1184" alt="image" src="https://github.com/user-attachments/assets/f89ec73d-9202-438f-af8b-2c475e693b81" />


##  Repository Structure

The project follows a clean, modular structure:
* `db/`: Contains the raw CSV datasets from the tournament.
* `utils.py`: A Python module containing the data wrangling, cleaning, and transformation functions using Pandas.
* `vct_paris_2025_meta_analysis.ipynb`: The main Jupyter Notebook containing the narrative analysis and Matplotlib/Seaborn visualizations.

##  Technologies Used
* **Python** (Pandas, Matplotlib, Seaborn)
* **Jupyter Notebook**
* **Data Wrangling & EDA**


## Data Source
The dataset used in this analysis was sourced from Kaggle. You can find the original data here: [Valorant Champions Tour 2025: Paris Dataset](https://www.kaggle.com/datasets/piyush86kumar/valorant-champions-tour-2025-paris). All credits for data collection and aggregation go to the original author.


##  How to Run Locally
1. Clone this repository.
2. Install the required libraries: `pip install pandas matplotlib seaborn`
3. Run all cells in `vct_paris_2025_meta_analysis.ipynb`.


##  Author
**[Wenxiang Xia]**
* [LinkedIn]([www.linkedin.com/in/wenxiang-xia](https://www.linkedin.com/in/wenxiang-xia))
