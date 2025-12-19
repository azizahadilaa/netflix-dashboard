import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ===============================
# CONFIG
# ===============================
st.set_page_config(
    page_title="Netflix Dashboard",
    page_icon="🎬",
    layout="wide"
)

# ===============================
# LOAD DATA
# ===============================
@st.cache_data
def load_data():
    df = pd.read_csv("netflix.csv")
    df = df.dropna(subset=["title", "type", "release_year"])
    return df

df = load_data()

# ===============================
# STRUCTURE DATA (SDA)
# ===============================
# List
titles_list = df["title"].tolist()

# Dictionary
rating_dict = df["rating"].value_counts().to_dict()
genre_dict = df["listed_in"].str.split(", ").explode().value_counts().to_dict()

# ===============================
# SIDEBAR
# ===============================
st.sidebar.title("🎛️ Filter Data")

type_filter = st.sidebar.selectbox(
    "Pilih Tipe Konten",
    ["All"] + df["type"].unique().tolist()
)

rating_filter = st.sidebar.selectbox(
    "Pilih Rating",
    ["All"] + df["rating"].dropna().unique().tolist()
)

search_title = st.sidebar.text_input("🔍 Cari Judul")

sort_year = st.sidebar.selectbox(
    "Urutkan Tahun Rilis",
    ["Default", "Terlama → Terbaru", "Terbaru → Terlama"]
)

# ===============================
# FILTERING & SEARCHING
# ===============================
filtered_df = df.copy()

if type_filter != "All":
    filtered_df = filtered_df[filtered_df["type"] == type_filter]

if rating_filter != "All":
    filtered_df = filtered_df[filtered_df["rating"] == rating_filter]

if search_title:
    filtered_df = filtered_df[
        filtered_df["title"].str.contains(search_title, case=False)
    ]

# ===============================
# SORTING
# ===============================
if sort_year == "Terlama → Terbaru":
    filtered_df = filtered_df.sort_values("release_year")
elif sort_year == "Terbaru → Terlama":
    filtered_df = filtered_df.sort_values("release_year", ascending=False)

# ===============================
# HEADER
# ===============================
st.title("🎬 Netflix Content Dashboard")
st.markdown(
    "Dashboard interaktif untuk analisis konten Netflix menggunakan **Streamlit** "
    "dan penerapan **Struktur Data dan Algoritma**."
)

# ===============================
# METRICS
# ===============================
col1, col2, col3 = st.columns(3)

col1.metric("Total Konten", len(filtered_df))
col2.metric("Movies", len(filtered_df[filtered_df["type"] == "Movie"]))
col3.metric("TV Shows", len(filtered_df[filtered_df["type"] == "TV Show"]))

# ===============================
# CHARTS
# ===============================
st.subheader("📊 Visualisasi Data")

col_left, col_right = st.columns(2)

# Chart 1: Type Distribution
with col_left:
    type_count = filtered_df["type"].value_counts()
    fig1, ax1 = plt.subplots()
    ax1.bar(type_count.index, type_count.values)
    ax1.set_title("Distribusi Tipe Konten")
    st.pyplot(fig1)

# Chart 2: Rating Distribution
with col_right:
    rating_count = filtered_df["rating"].value_counts().head(10)
    fig2, ax2 = plt.subplots()
    ax2.barh(rating_count.index, rating_count.values)
    ax2.set_title("Top Rating Konten")
    st.pyplot(fig2)

# ===============================
# TABLE
# ===============================
st.subheader("📄 Data Konten")
st.dataframe(
    filtered_df[
        ["title", "type", "release_year", "rating", "listed_in"]
    ].reset_index(drop=True),
    use_container_width=True
)

# ===============================
# SDA EXPLANATION
# ===============================
st.subheader("📌 Implementasi Struktur Data & Algoritma")

st.markdown("""
- **List** digunakan untuk menyimpan daftar judul konten.
- **Dictionary** digunakan untuk menyimpan frekuensi rating dan genre.
- **Searching** dilakukan menggunakan pencarian string pada judul.
- **Sorting** dilakukan berdasarkan tahun rilis.
- **Filtering** dilakukan berdasarkan tipe dan rating konten.
""")
