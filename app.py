import streamlit as st
import pandas as pd
import joblib

# Add hover effect CSS
st.markdown("""
<style>
.stImage {
    transition: all 0.3s ease;
    border-radius: 10px;
    overflow: hidden;
}

.stImage:hover {
    transform: translateY(-10px) scale(1.05);
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
}
</style>
""", unsafe_allow_html=True)

st.set_page_config(layout="wide")
st.title("Smart Movie Recommender 🎬")
st.markdown("<h5 style='color: red;'><em>Find. Watch. Enjoy.</em></h5>", unsafe_allow_html=True)



@st.cache_data(show_spinner=False)
def load_df_and_url():
    df = pd.read_csv("movie_recommender_clean.csv")
    url_df = pd.read_csv("url_clean.csv")
    return df, url_df

def load_models():
    cv = joblib.load("count_vectorizer.pkl")
    similarity = joblib.load("similarity_matrix.pkl")
    return cv, similarity

df, url_df = load_df_and_url()
cv, similarity = load_models()

BASE_IMAGE_URL = "https://image.tmdb.org/t/p/w500"

def recommend(movie_title, num_results):
    try:
        movie_index = df[df['title'] == movie_title].index[0]
    except IndexError:
        st.error("Movie not found in database.")
        return []

    distances = similarity[movie_index]
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:num_results+1]

    recommendations = []
    for i in movie_list:
        title = df.iloc[i[0]].title
        path_series = url_df.loc[url_df['title'] == title, 'backdrop_path']

        if not path_series.empty and pd.notna(path_series.values[0]):
            img_url = BASE_IMAGE_URL + path_series.values[0]
        else:
            img_url = "https://placehold.co/500x281?text=No+Image"

        recommendations.append((title, img_url))

    return recommendations

movie_list = df['title'].values
selected_movie = st.selectbox("Select a movie you like:", movie_list)
num_recs = st.slider("Number of recommendations", min_value=5, max_value=10, value=5)

if st.button("Recommend"):
    recs = recommend(selected_movie, num_recs)

    # Function to always render in 5 "slots"
    def render_row(row_movies):
        cols = st.columns(5)  # Always 5 columns, even if fewer movies
        for idx in range(5):
            if idx < len(row_movies):
                title, img_url = row_movies[idx]
                with cols[idx]:
                    st.image(img_url, use_container_width=True)
                    st.caption(title)
            else:
                with cols[idx]:
                    st.empty()

    # First row
    render_row(recs[:5])

    # Second row (if needed)
    if len(recs) > 5:
        render_row(recs[5:])


