# League of Legends Champion Recommender

![License](https://img.shields.io/badge/license-MIT-blue.svg) ![React](https://img.shields.io/badge/frontend-React-61DAFB.svg) ![Python](https://img.shields.io/badge/backend-FastAPI-009688.svg) ![ML](https://img.shields.io/badge/model-RandomForest-orange.svg)

![App Screenshot](assets/demo.png)

A full-stack machine learning application that analyzes a player's recent *League of Legends* match history to recommend the optimal champion for their specific playstyle.

##About The Project

This project bridges the gap between raw game data and actionable insights. By leveraging the Riot Games API and a custom Random Forest classifier, the application predicts which champions a user is most likely to win with based on their performance metrics (KDA, Gold per Minute, Damage Share, etc.).

### Key Features
* **Real-Time Inference:** Fetches live match data using the Riot Games API.
* **ML-Powered Predictions:** Uses a trained Random Forest model (`scikit-learn`) to calculate win probability for specific champions.
* **Dynamic UI:** A responsive React frontend that visualizes recommendations with high-quality champion art from Data Dragon.
* **Role-Based Filtering:** Allows users to filter recommendations by lane (Top, Jungle, Mid, ADC, Support).

## Under the hood

**Frontend**
* **React (Vite):** For a fast, interactive user interface.
* **Tailwind CSS:** For modern, responsive styling.

**Backend**
* **Python (FastAPI):** High-performance API to handle data fetching and model inference.
* **Scikit-Learn:** For training the Random Forest Classifier and processing data pipelines.
* **Pandas:** For data manipulation and feature engineering.

**Data Source**
* **Riot Games API:** For retrieving summoner stats and match history.

## Works

1.  **Data Extraction:** The backend pulls the last ~20 ranked matches for the given Summoner Name.
2.  **Feature Engineering:** Raw stats (CS/min, Vision Score, Objective Control) are processed into a feature vector.
3.  **Model Inference:** The input vector is passed through a pre-trained `RandomForestClassifier`.
4.  **Recommendation:** The model returns a list of champions with the highest predicted win probability for that specific user.

##

[lol-champ-rec] isn’t endorsed by Riot Games and doesn’t reflect the views or opinions of Riot Games or anyone officially involved in producing or managing Riot Games properties. Riot Games, and all associated properties are trademarks or registered trademarks of Riot Games, Inc.