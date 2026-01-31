import streamlit as st
from tmdb_api import get_genres, discover_movies
from config import IMAGE_BASE_URL

st.set_page_config(page_title="Movie Recommendation Engine", layout="wide")

st.markdown(
    """
    <style>
    /* Container */
    .logo-box {
        display: inline-block;
        padding: 22px 34px;
        border-radius: 18px;
        border: 2px solid transparent;
        background:
            linear-gradient(#0b0f14, #0b0f14) padding-box,
            linear-gradient(120deg, #ff7a18, #9b5cff) border-box;
        box-shadow: 0 0 25px rgba(255,122,24,0.35);
        animation: frameGlow 3s infinite alternate;
    }

    /* Logo text */
    .logo-text {
        font-size: 48px;
        font-weight: 900;
        letter-spacing: 1.5px;
        background: linear-gradient(90deg, #ff7a18, #9b5cff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow: 0 0 18px rgba(255,122,24,0.55);
        animation: textGlow 2.5s infinite alternate;
        display: flex;
        align-items: center;
        gap: 14px;
    }

    /* Caption */
    .logo-caption {
        margin-top: 6px;
        margin-left: 58px;
        font-size: 15px;
        font-weight: 700;
        color: #ff7a18;
        letter-spacing: 0.8px;
    }

    /* Animations */
    @keyframes textGlow {
        from {
            text-shadow: 0 0 10px rgba(255,122,24,0.4);
        }
        to {
            text-shadow: 0 0 22px rgba(155,92,255,0.8);
        }
    }

    @keyframes frameGlow {
        from {
            box-shadow: 0 0 18px rgba(255,122,24,0.35);
        }
        to {
            box-shadow: 0 0 32px rgba(155,92,255,0.6);
        }
    }
    </style>

    <div class="logo-box">
        <div class="logo-text">🎬 FlickFind</div>
        <div class="logo-caption">Discover. Decide. Watch.</div>
    </div>
    """,
    unsafe_allow_html=True
)


# ---------- CACHE ----------
@st.cache_data(ttl=600)
def cached_genres():
    return get_genres()

@st.cache_data(ttl=300)
def cached_movies(genre_id, sort_by, page):
    return discover_movies(genre_id, sort_by, page)

# ---------- SESSION ----------
if "page" not in st.session_state:
    st.session_state.page = 1

# ---------- SIDEBAR ----------
st.sidebar.header("🎭 Filter Movies")

genres = cached_genres()
genre_map = {g["name"]: g["id"] for g in genres}

selected_genre = st.sidebar.selectbox(
    "Select Genre",
    ["All"] + list(genre_map.keys())
)

st.sidebar.header("🔃 Sort By")

sort_options = {
    "Popularity": "popularity.desc",
    "User Rating": "vote_average.desc",
    "Release Date": "release_date.desc"
}

sort_choice = st.sidebar.radio(
    "Choose sorting method",
    list(sort_options.keys())
)

# Reset page on change
if st.session_state.get("last_genre") != selected_genre or \
   st.session_state.get("last_sort") != sort_choice:
    st.session_state.page = 1

st.session_state.last_genre = selected_genre
st.session_state.last_sort = sort_choice

# Pagination
col1, col2 = st.sidebar.columns(2)
with col1:
    if st.button("⬅"):
        st.session_state.page = max(1, st.session_state.page - 1)
with col2:
    if st.button("➡"):
        st.session_state.page += 1

st.sidebar.write(f"Page: {st.session_state.page}")

# ---------- DATA ----------
genre_id = None if selected_genre == "All" else genre_map[selected_genre]
sort_value = sort_options[sort_choice]

movies = cached_movies(genre_id, sort_value, st.session_state.page)

# ---------- UI ----------
st.subheader(f"🎥 Recommended Movies ({len(movies)})")

if not movies:
    st.error("TMDB temporarily unavailable. Please retry.")
else:
    cols = st.columns(4)
    for i, movie in enumerate(movies):
        with cols[i % 4]:
            if movie.get("poster_path"):
                st.image(
                    IMAGE_BASE_URL + movie["poster_path"],
                    use_container_width=True
                )
            st.markdown(f"**{movie.get('title', 'N/A')}**")
            st.write(f"⭐ {movie.get('vote_average', 'N/A')}")
            st.write(f"📅 {movie.get('release_date', 'N/A')}")
