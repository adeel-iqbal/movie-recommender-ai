# 🎬 Smart Movie Recommender
A content-based movie recommendation system built with Python and Streamlit that leverages Natural Language Processing (NLP) and similarity algorithms to suggest movies based on user preferences, helping users discover films tailored to their taste.

🔗 Try it live: [movie-recommender-ai-007.streamlit.app](https://movie-recommender-ai-007.streamlit.app/)

---

## 🎯 About the Project
This project implements a **content-based filtering** recommendation approach, where the system analyzes movie metadata such as titles, genres, and descriptions, converting them into numerical vectors using **Count Vectorizer**. It then calculates similarity scores between movies using **Cosine Similarity**. The higher the similarity score between movies, the more relevant they are to each other.

Users select a movie they like, and the app recommends similar movies, providing a personalized and intuitive movie discovery experience. The app features a modern, responsive UI built with Streamlit, enhanced with custom CSS animations and hover effects for an engaging user interface. Movie posters accompany recommendations to add a visual touch.

---

## ✨ Features
- **🎭 Content-Based Recommendations**: Suggests movies similar to user-selected titles based on content similarity
- **🖥️ Interactive UI**: Built with Streamlit, supports dynamic user interaction  
- **🖼️ Visual Recommendations**: Displays movie posters along with titles for a richer experience
- **⚡ Performance Optimized**: Uses cached data loading and efficient model serialization for fast recommendations
- **🎨 Custom Styling**: Enhanced with CSS animations, hover effects, and gradients for an engaging look

---

## 📁 Project Structure
```
movie-recommender-ai/
│
├── movie_recommender.ipynb          # Jupyter notebook for data preprocessing and prototyping
├── app.py                           # Main Streamlit app script
├── movie_recommender_clean.csv      # Cleaned dataset containing movie metadata
├── url_clean.csv                    # Dataset containing URLs for movie posters
├── count_vectorizer.pkl             # Serialized CountVectorizer model
├── similarity_matrix.pkl            # Serialized cosine similarity matrix
├── requirements.txt                 # Project dependencies for easy setup
├── README.md                        # This file
├── .gitignore                       # Files and folders ignored by git
└── assets/
    └── preview.png                  # Project preview image
```

---

## 🚀 How to Use
1. Visit the [Live App](https://movie-recommender-ai-007.streamlit.app/) 🌐
2. Select a movie from the dropdown menu 🎬  
3. Choose the number of recommendations using the slider 🎚️
4. Click **"Recommend"** to see similar movies with their posters 📽️

---

## 🛠️ Tech Stack
**Python** | **Streamlit** | **Pandas** | **NumPy** | **Scikit-learn** | **Joblib** | **NLP** | **Jupyter Notebook** | **Git**

---

## 🧪 Run Locally
```bash
# Clone the repo
git clone https://github.com/adeel-iqbal/movie-recommender-ai.git
cd movie-recommender-ai

# Activate your virtual environment (if any)
# Example:
# python -m venv venv
# source venv/bin/activate  (or venv\Scripts\activate on Windows)

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

---

## 📝 Notes
- The large model and dataset files (`similarity_matrix.pkl` and `movie_recommender_clean.csv`) are managed with **Git LFS** due to size constraints 📦
- Make sure **Git LFS** is installed if cloning the repo for the first time 🔧

---

## 🖼️ App Preview
Here's the screenshots of the app interface:

![App Screenshot](assets/preview.png)

---

## 👤 Author
Made with ❤️ by **Adeel Iqbal**  
🔗 GitHub: [@adeel-iqbal](https://github.com/adeel-iqbal) | 💼 LinkedIn: [adeeliqbalmemon](https://www.linkedin.com/in/adeeliqbalmemon)

Feel free to reach out for questions or collaborations! 🤝
