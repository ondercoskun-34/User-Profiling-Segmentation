import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import joblib
from pathlib import Path
from urllib.parse import quote


# =====================================================
# SAYFA AYARLARI
# =====================================================

st.set_page_config(
    page_title="SegmentIQ | Behavioral Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# =====================================================
# MODEL DOSYALARINI YÜKLE
# =====================================================

BASE_DIR = Path(__file__).resolve().parent


@st.cache_resource
def load_model():

    model = joblib.load(BASE_DIR / "model.pkl")
    sc = joblib.load(BASE_DIR / "scaler.pkl")
    columns = joblib.load(BASE_DIR / "columns.pkl")

    return model, sc, list(columns)


try:
    model, sc, columns = load_model()

except Exception as e:

    st.error("Model files could not be loaded.")
    st.code(str(e))
    st.stop()


expected_columns = [
    "Likes and Reactions",
    "Time Spent Online (hrs/weekday)",
    "Time Spent Online (hrs/weekend)",
    "Click-Through Rates (CTR)"
]


if (
    columns != expected_columns
    or model.n_features_in_ != 4
    or sc.n_features_in_ != 4
    or model.n_clusters != 5
):

    st.error("Please load the latest four-feature model files.")
    st.stop()


# Küme merkezlerini gerçek değerlere dönüştür
centers = pd.DataFrame(
    sc.inverse_transform(model.cluster_centers_),
    columns=columns
)


# =====================================================
# ARKA PLAN DESENİ
# =====================================================

background_svg = """
<svg xmlns="http://www.w3.org/2000/svg"
width="650" height="650" viewBox="0 0 650 650">

<g fill="none" stroke="#80aec8"
stroke-width="1.2" opacity="0.24">

<path d="M40 80 L155 35 L235 145 L105 210 Z"/>
<path d="M40 80 L235 145"/>
<path d="M155 35 L105 210"/>

<path d="M415 255 L550 185 L615 310 L475 390 Z"/>
<path d="M415 255 L615 310"/>
<path d="M550 185 L475 390"/>

<path d="M65 455 L195 405 L275 525 L140 605 Z"/>
<path d="M65 455 L275 525"/>
<path d="M195 405 L140 605"/>

<path d="M235 145 L415 255"/>
<path d="M105 210 L195 405"/>
<path d="M275 525 L475 390"/>

</g>

<g fill="#1686a2" opacity="0.18">

<circle cx="40" cy="80" r="5"/>
<circle cx="155" cy="35" r="7"/>
<circle cx="235" cy="145" r="5"/>
<circle cx="105" cy="210" r="6"/>

<circle cx="415" cy="255" r="6"/>
<circle cx="550" cy="185" r="5"/>
<circle cx="615" cy="310" r="7"/>
<circle cx="475" cy="390" r="5"/>

<circle cx="65" cy="455" r="5"/>
<circle cx="195" cy="405" r="7"/>
<circle cx="275" cy="525" r="6"/>
<circle cx="140" cy="605" r="5"/>

</g>
</svg>
"""

background = quote(background_svg)


# =====================================================
# SAYFA TASARIMI
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #edf4fa;
    background-image:
        radial-gradient(
            ellipse at top left,
            #d8eaf7aa,
            transparent 55%
        ),
        radial-gradient(
            ellipse at bottom right,
            #c9f0eb99,
            transparent 55%
        ),
        url("data:image/svg+xml,BACKGROUND_IMAGE");
    background-attachment: fixed;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1320px;
    padding-top: 3rem;
    padding-bottom: 3rem;
}

.hero {
    text-align: center;
    padding: 25px 0 35px 0;
}

.hero-label {
    color: #086b70;
    font-size: 14px;
    font-weight: 800;
    letter-spacing: 5px;
    margin-bottom: 12px;
}

.hero-title {
    font-size: clamp(48px, 7vw, 76px);
    font-weight: 900;
    color: #102b46;
    letter-spacing: -3px;
    line-height: 1.1;
}

.hero-title span {
    color: #008678;
}

.hero-subtitle {
    color: #344e65;
    font-size: 19px;
    font-weight: 500;
    margin-top: 15px;
}

.metric-card {
    background: #ffffff;
    border: 1px solid #d6e3ec;
    border-radius: 19px;
    padding: 26px 12px;
    text-align: center;
    box-shadow: 0 8px 24px #193f6210;
    transition: 0.25s ease;
}

.metric-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 30px #193f6220;
}

.metric-value {
    font-size: 34px;
    font-weight: 850;
    line-height: 1.3;
}

.metric-label {
    color: #345069;
    font-size: 16px;
    font-weight: 600;
    margin-top: 8px;
}

.section-heading {
    display: flex;
    align-items: center;
    gap: 13px;
    margin-top: 35px;
    margin-bottom: 10px;
}

.section-number {
    background: #123854;
    color: white;
    border-radius: 11px;
    padding: 8px 13px;
    font-size: 16px;
    font-weight: 750;
}

.section-title {
    font-size: 26px;
    font-weight: 800;
    color: #102b46;
}

.section-description {
    color: #3b5267;
    font-size: 17px;
    font-weight: 500;
    margin-bottom: 18px;
    line-height: 1.6;
}

[data-testid="stForm"] {
    background: #ffffff;
    border: 1px solid #d4e1eb;
    border-radius: 22px;
    padding: 28px;
    box-shadow: 0 10px 30px #17395212;
}

[data-testid="stWidgetLabel"] p {
    color: #15324c !important;
    font-size: 17px !important;
    font-weight: 700 !important;
}

[data-testid="stNumberInput"] input {
    color: #102b46 !important;
    background: #f0f6fb !important;
    font-size: 18px !important;
    font-weight: 650 !important;
}

[data-testid="stNumberInput"] button {
    background: #e1edf6 !important;
    color: #123854 !important;
}

[data-testid="stNumberInput"] [data-baseweb="input"] {
    border: 1px solid #b8cddd !important;
    border-radius: 10px !important;
    background: #f0f6fb !important;
}

[data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background: #ffffff !important;
    color: #102b46 !important;
    border: 1px solid #b8cddd !important;
    border-radius: 12px !important;
    min-height: 50px;
}

[data-testid="stSelectbox"] [data-baseweb="select"] span {
    color: #102b46 !important;
    font-size: 16px !important;
}

[data-testid="stSelectbox"] svg {
    fill: #15324c !important;
}

[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(
        110deg,
        #123854,
        #006c70,
        #007c70
    ) !important;
    color: white !important;
    border: none !important;
    border-radius: 14px !important;
    min-height: 58px !important;
    box-shadow: 0 8px 22px #006c7030;
    transition: 0.25s ease;
}

[data-testid="stFormSubmitButton"] button p {
    color: #ffffff !important;
    font-size: 19px !important;
    font-weight: 750 !important;
}

[data-testid="stFormSubmitButton"] button:hover {
    transform: translateY(-3px);
    box-shadow: 0 12px 28px #006c7050;
}

.result-card {
    border-radius: 22px;
    text-align: center;
    padding: 36px 25px;
    margin-top: 10px;
    margin-bottom: 12px;
    box-shadow: 0 12px 35px #17395220;
}

.result-label {
    color: #ffffff;
    font-size: 15px;
    letter-spacing: 4px;
    font-weight: 750;
}

.result-name {
    color: #ffffff;
    font-size: clamp(28px, 4vw, 42px);
    font-weight: 850;
    margin-top: 12px;
}

.result-description {
    color: #ffffff;
    font-size: 18px;
    line-height: 1.7;
    max-width: 850px;
    margin: 12px auto 0 auto;
}

.insight-card {
    background: #ffffff;
    border: 1px solid #d7e4ee;
    border-radius: 18px;
    padding: 25px;
    min-height: 185px;
    box-shadow: 0 8px 24px #17395210;
}

.insight-title {
    font-size: 20px;
    font-weight: 800;
    margin-bottom: 12px;
}

.insight-text {
    font-size: 17px;
    color: #30475d;
    line-height: 1.7;
}

.channel-box {
    background: #ffffff;
    border: 1px solid #d7e4ee;
    border-radius: 15px;
    margin-top: 15px;
    padding: 20px 25px;
    color: #243e55;
    font-size: 17px;
    line-height: 1.7;
    box-shadow: 0 5px 18px #17395210;
}

[data-testid="stPlotlyChart"] {
    background: #ffffff;
    border: 1px solid #d6e3ec;
    border-radius: 20px;
    padding: 10px;
    box-shadow: 0 8px 25px #17395210;
    overflow: hidden;
}

.chart-note {
    color: #3c5368;
    font-size: 15px;
    font-weight: 500;
    text-align: center;
    margin-top: 8px;
    margin-bottom: 22px;
}

.table-box {
    border-radius: 16px;
    overflow-x: auto;
    background: white;
    border: 1px solid #d4e1eb;
    box-shadow: 0 8px 22px #17395210;
}

.comparison-table {
    width: 100%;
    border-collapse: collapse;
    text-align: left;
    min-width: 520px;
}

.comparison-table th {
    background: #123854;
    color: #ffffff !important;
    padding: 18px;
    font-size: 16px;
    font-weight: 700;
}

.comparison-table td {
    padding: 17px 18px;
    color: #203d54 !important;
    font-size: 16px;
    font-weight: 550;
    border-bottom: 1px solid #dce7ef;
}

.comparison-table tr:nth-child(even) {
    background: #edf5fa;
}

.comparison-table tr:hover {
    background: #d9f1ef;
}

.comparison-table td:nth-child(2) {
    color: #006b62 !important;
    font-weight: 800;
}

[data-testid="stDownloadButton"] button {
    background: #123854 !important;
    border: none !important;
    border-radius: 12px !important;
    min-height: 52px !important;
}

[data-testid="stDownloadButton"] button p {
    color: white !important;
    font-size: 17px !important;
    font-weight: 700 !important;
}

[data-testid="stDownloadButton"] button:hover {
    background: #006c70 !important;
}

[data-testid="stExpander"] {
    background: #ffffff;
    border-radius: 15px;
    border: 1px solid #d4e1eb;
}

[data-testid="stExpander"] p,
[data-testid="stExpander"] li,
[data-testid="stExpander"] summary,
[data-testid="stExpander"] strong {
    color: #15324c !important;
    font-size: 16px !important;
}

[data-testid="stExpander"] svg {
    color: #15324c !important;
}

.footer {
    background: linear-gradient(
        120deg,
        #102b46,
        #123e51
    );
    border-radius: 22px;
    padding: 32px 20px;
    margin-top: 40px;
    text-align: center;
}

.footer-tech {
    color: #d6e6f5;
    font-size: 15px;
    font-weight: 500;
    margin-bottom: 20px;
}

.footer-role {
    color: #5eead4;
    font-size: 13px;
    letter-spacing: 4px;
    font-weight: 750;
}

.footer-name {
    color: #ffffff;
    font-size: 26px;
    font-weight: 800;
    margin-top: 8px;
}

.footer-copy {
    color: #c2d6e9;
    font-size: 14px;
    margin-top: 14px;
}

@media (max-width: 768px) {

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .hero-title {
        font-size: 48px;
    }

    .hero-subtitle {
        font-size: 16px;
    }

    .section-title {
        font-size: 22px;
    }

    .metric-value {
        font-size: 28px;
    }

    [data-testid="stForm"] {
        padding: 18px;
    }

}

</style>
""".replace("BACKGROUND_IMAGE", background),
unsafe_allow_html=True)


# =====================================================
# BÖLÜM BAŞLIKLARI
# =====================================================

def section(number, title, description):

    st.markdown(f"""
<div class="section-heading">
<div class="section-number">{number}</div>
<div class="section-title">{title}</div>
</div>
<div class="section-description">{description}</div>
""", unsafe_allow_html=True)


# =====================================================
# SEGMENT BİLGİLERİ
# =====================================================

segments = {

    0: {
        "name": "Selective Clickers",
        "color": "#075d9c",
        "color2": "#16436c",
        "description":
            "Lower social engagement with relatively high "
            "advertising click-through rates.",
        "behavior":
            "These users generate fewer likes and reactions "
            "while showing comparatively strong interest "
            "in selected advertisements.",
        "strategy":
            "Test personalized advertisements and relevant "
            "product recommendations.",
        "channel":
            "Personalized advertising and product recommendations"
    },

    1: {
        "name": "Social Enthusiasts",
        "color": "#6737b8",
        "color2": "#392775",
        "description":
            "Socially active users with the highest average "
            "number of likes and reactions.",
        "behavior":
            "These users frequently engage with social content "
            "and demonstrate relatively strong advertising engagement.",
        "strategy":
            "Test interactive content, community campaigns "
            "and social media promotions.",
        "channel":
            "Social media and interactive content"
    },

    2: {
        "name": "Weekend Responders",
        "color": "#007569",
        "color2": "#064c49",
        "description":
            "Weekend-oriented users with the highest "
            "average advertising click-through rate.",
        "behavior":
            "These users spend more time online during "
            "weekends and show strong advertising interaction.",
        "strategy":
            "Test weekend campaigns, personalized advertisements "
            "and time-limited offers.",
        "channel":
            "Weekend campaigns and special offers"
    },

    3: {
        "name": "Active Browsers",
        "color": "#a64908",
        "color2": "#71351a",
        "description":
            "Users with the longest average online activity "
            "and relatively low advertising click-through rates.",
        "behavior":
            "These users spend considerable time online "
            "while showing limited advertising interaction.",
        "strategy":
            "Test educational content, informative videos "
            "and less intrusive advertising formats.",
        "channel":
            "Video content and brand awareness"
    },

    4: {
        "name": "Low Engagement Users",
        "color": "#b42345",
        "color2": "#711d3a",
        "description":
            "Users with the lowest average weekday activity "
            "and advertising click-through rate.",
        "behavior":
            "These users show relatively limited advertising "
            "interaction and low weekday activity.",
        "strategy":
            "Test re-engagement campaigns, introductory offers "
            "and carefully timed notifications.",
        "channel":
            "Re-engagement campaigns and introductory offers"
    }
}


# =====================================================
# ANA BAŞLIK
# =====================================================

st.markdown("""
<div class="hero">
<div class="hero-label">BEHAVIORAL INTELLIGENCE</div>
<div class="hero-title">Segment<span>IQ</span></div>
<div class="hero-subtitle">
AI-Powered User Profiling & Behavioral Segmentation
</div>
</div>
""", unsafe_allow_html=True)


# =====================================================
# İSTATİSTİK KARTLARI
# =====================================================

metrics = [
    ("1,000", "User Profiles", "#075d9c"),
    ("04", "Behavioral Features", "#007569"),
    ("05", "User Segments", "#6737b8"),
    ("0.2038", "Silhouette Score", "#a64908")
]

metric_cols = st.columns(4)

for col, (value, label, color) in zip(metric_cols, metrics):

    with col:

        st.markdown(f"""
<div class="metric-card" style="border-top:5px solid {color};">
<div class="metric-value" style="color:{color};">{value}</div>
<div class="metric-label">{label}</div>
</div>
""", unsafe_allow_html=True)


# =====================================================
# KULLANICI PROFİLİ
# =====================================================

section(
    "01",
    "User Behavior Profile",
    "Enter behavioral metrics or explore a sample user profile."
)


# Örnek kullanıcı değerleri
examples = {
    "Custom User": (5000, 2.75, 4.60, 12.50),
    "Profile A": (1500, 4.40, 2.50, 19.00),
    "Profile B": (9300, 3.40, 2.00, 17.50),
    "Profile C": (4100, 1.20, 7.50, 22.00),
    "Profile D": (6200, 4.70, 7.60, 6.50),
    "Profile E": (3200, 1.00, 3.80, 2.50)
}


selected_profile = st.selectbox(
    "Sample User Profile",
    list(examples.keys())
)


if st.session_state.get("last_profile") != selected_profile:

    st.session_state.pop("analysis", None)
    st.session_state.last_profile = selected_profile


values = examples[selected_profile]


# =====================================================
# KULLANICI GİRİŞ FORMU
# =====================================================

with st.form("user_form"):

    col1, col2 = st.columns(2, gap="large")

    with col1:

        likes = st.number_input(
            "Likes and Reactions",
            min_value=0,
            max_value=1000000,
            value=values[0],
            step=100,
            key=f"likes_{selected_profile}"
        )

        weekday = st.number_input(
            "Weekday Online Time (Hours)",
            min_value=0.0,
            max_value=24.0,
            value=values[1],
            step=0.10,
            format="%.2f",
            key=f"weekday_{selected_profile}"
        )

    with col2:

        ctr = st.number_input(
            "Click-Through Rate (%)",
            min_value=0.0,
            max_value=100.0,
            value=values[3],
            step=0.10,
            format="%.2f",
            key=f"ctr_{selected_profile}"
        )

        weekend = st.number_input(
            "Weekend Online Time (Hours)",
            min_value=0.0,
            max_value=24.0,
            value=values[2],
            step=0.10,
            format="%.2f",
            key=f"weekend_{selected_profile}"
        )

    st.markdown("<br>", unsafe_allow_html=True)

    left, middle, right = st.columns([1, 2, 1])

    with middle:

        submitted = st.form_submit_button(
            "Analyze User Profile  →",
            use_container_width=True
        )


# =====================================================
# MODEL TAHMİNİ
# =====================================================

if submitted:

    user_data = pd.DataFrame(
        [[likes, weekday, weekend, ctr / 100]],
        columns=columns
    )

    user_scaled = sc.transform(user_data)

    prediction = int(model.predict(user_scaled)[0])

    st.session_state.analysis = {
        "cluster": prediction,
        "likes": likes,
        "weekday": weekday,
        "weekend": weekend,
        "ctr": ctr
    }


# =====================================================
# SONUÇ KARTI
# =====================================================

if "analysis" in st.session_state:

    result = st.session_state.analysis

    cluster = result["cluster"]

    likes = result["likes"]
    weekday = result["weekday"]
    weekend = result["weekend"]
    ctr = result["ctr"]

    segment = segments[cluster]

    color = segment["color"]
    color2 = segment["color2"]
    name = segment["name"]


    section(
        "02",
        "Segmentation Result",
        "Your behavioral segment based on the trained K-Means model."
    )


    # Eğitim aralığının dışındaki değerleri kontrol et
    if not (
        101 <= likes <= 9973
        and 0.5 <= weekday <= 5.0
        and 1.0 <= weekend <= 8.0
        and 0 <= ctr <= 25.0
    ):

        st.warning(
            "Some inputs are outside the training data range. "
            "Interpret the result with caution."
        )


    st.markdown(f"""
<div class="result-card" style="
background:linear-gradient(120deg,{color},{color2});">
<div class="result-label">
USER SEGMENT &nbsp; / &nbsp; CLUSTER {cluster}
</div>
<div class="result-name">{name}</div>
<div class="result-description">
{segment["description"]}
</div>
</div>
""", unsafe_allow_html=True)


    # =================================================
    # DAVRANIŞ VE PAZARLAMA ÖNERİLERİ
    # =================================================

    c1, c2 = st.columns(2)

    with c1:

        st.markdown(f"""
<div class="insight-card" style="border-top:4px solid {color};">
<div class="insight-title" style="color:{color};">
Behavioral Insights
</div>
<div class="insight-text">
{segment["behavior"]}
</div>
</div>
""", unsafe_allow_html=True)

    with c2:

        st.markdown(f"""
<div class="insight-card" style="border-top:4px solid {color};">
<div class="insight-title" style="color:{color};">
Marketing Strategy
</div>
<div class="insight-text">
{segment["strategy"]}
</div>
</div>
""", unsafe_allow_html=True)


    st.markdown(f"""
<div class="channel-box" style="border-left:6px solid {color};">
<strong style="color:{color};font-size:18px;">
Suggested Marketing Channel
</strong>
<br>
{segment["channel"]}
</div>
""", unsafe_allow_html=True)


    # =================================================
    # DAVRANIŞ ANALİZİ
    # =================================================

    section(
        "03",
        "Behavioral Analytics",
        "Compare your profile with the average behavior of your segment."
    )


    center = centers.iloc[cluster]

    user_values = [
        likes,
        weekday,
        weekend,
        ctr
    ]

    segment_values = [
        center.iloc[0],
        center.iloc[1],
        center.iloc[2],
        center.iloc[3] * 100
    ]


    # =================================================
    # RADAR GRAFİĞİ
    # =================================================

    categories = [
        "Likes & Reactions",
        "Weekday Activity",
        "Weekend Activity",
        "Click-Through Rate"
    ]

    limits = [9973, 5.0, 8.0, 25.0]

    user_normalized = [
        value / limit * 100
        for value, limit in zip(user_values, limits)
    ]

    segment_normalized = [
        value / limit * 100
        for value, limit in zip(segment_values, limits)
    ]

    radar_max = max(
        100,
        max(user_normalized) * 1.10
    )


    fig = go.Figure()


    # Kullanıcı grafiği
    fig.add_trace(go.Scatterpolar(
        r=user_normalized + [user_normalized[0]],
        theta=categories + [categories[0]],
        name="Current User",
        fill="toself",
        fillcolor="rgba(0,102,204,0.16)",
        line=dict(
            color="#0066cc",
            width=4
        ),
        marker=dict(
            size=10,
            color="#0066cc"
        ),
        hovertemplate=(
            "%{theta}<br>"
            "Relative value: %{r:.1f}%"
            "<extra></extra>"
        )
    ))


    # Küme ortalaması grafiği
    fig.add_trace(go.Scatterpolar(
        r=segment_normalized + [segment_normalized[0]],
        theta=categories + [categories[0]],
        name="Segment Average",
        fill="toself",
        fillcolor="rgba(225,92,15,0.10)",
        line=dict(
            color="#d94f04",
            width=4,
            dash="dash"
        ),
        marker=dict(
            size=9,
            color="#d94f04",
            symbol="diamond"
        ),
        hovertemplate=(
            "%{theta}<br>"
            "Relative value: %{r:.1f}%"
            "<extra></extra>"
        )
    ))


    fig.update_layout(

        template="plotly_white",

        polar=dict(

            bgcolor="#f2f7fc",

            radialaxis=dict(
                visible=True,
                range=[0, radar_max],
                gridcolor="#a9bfd3",
                gridwidth=1.4,
                linecolor="#7593ad",
                tickfont=dict(
                    color="#243e55",
                    size=14
                )
            ),

            angularaxis=dict(
                gridcolor="#a9bfd3",
                linecolor="#7593ad",
                tickfont=dict(
                    color="#102b46",
                    size=16
                )
            )
        ),

        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",

        font=dict(
            color="#102b46",
            size=16
        ),

        height=500,

        margin=dict(
            l=100,
            r=100,
            t=65,
            b=100
        ),

        legend=dict(
            orientation="h",
            x=0.5,
            xanchor="center",
            y=-0.20,
            font=dict(
                color="#102b46",
                size=17
            ),
            bgcolor="#ffffff"
        ),

        hoverlabel=dict(
            bgcolor="#102b46",
            font_color="#ffffff",
            font_size=15
        )
    )


    st.plotly_chart(
        fig,
        use_container_width=True,
        theme=None,
        config={"displayModeBar": False}
    )


    st.markdown("""
<div class="chart-note">
Values are relative to the maximum observed training values.
They do not represent prediction confidence.
</div>
""", unsafe_allow_html=True)


    # =================================================
    # KARŞILAŞTIRMA TABLOSU
    # =================================================

    st.markdown(f"""
<div class="table-box">
<table class="comparison-table">
<thead>
<tr>
<th>Behavioral Feature</th>
<th>Current User</th>
<th>Segment Average</th>
</tr>
</thead>
<tbody>
<tr>
<td>Likes and Reactions</td>
<td>{likes:,}</td>
<td>{segment_values[0]:,.0f}</td>
</tr>
<tr>
<td>Weekday Online Time</td>
<td>{weekday:.2f} hrs</td>
<td>{segment_values[1]:.2f} hrs</td>
</tr>
<tr>
<td>Weekend Online Time</td>
<td>{weekend:.2f} hrs</td>
<td>{segment_values[2]:.2f} hrs</td>
</tr>
<tr>
<td>Click-Through Rate</td>
<td>{ctr:.2f}%</td>
<td>{segment_values[3]:.2f}%</td>
</tr>
</tbody>
</table>
</div>
""", unsafe_allow_html=True)


    # =================================================
    # SEGMENT DAĞILIMI
    # =================================================

    section(
        "04",
        "Segment Distribution",
        "Explore the distribution of users across all five segments."
    )


    counts = (
        pd.Series(model.labels_)
        .value_counts()
        .sort_index()
    )


    cluster_names = [
        f"Cluster {i}"
        for i in counts.index
    ]


    bar_colors = [
        segments[i]["color"]
        if i == cluster
        else "#80abc8"
        for i in counts.index
    ]


    fig2 = go.Figure()


    fig2.add_trace(go.Bar(

        x=cluster_names,

        y=counts.values,

        marker=dict(
            color=bar_colors
        ),

        text=counts.values,

        textposition="outside",

        textfont=dict(
            size=19,
            color="#102b46"
        ),

        customdata=[
            segments[i]["name"]
            for i in counts.index
        ],

        hovertemplate=(
            "<b>%{customdata}</b><br>"
            "Users: %{y}"
            "<extra></extra>"
        )
    ))


    fig2.update_layout(

        template="plotly_white",

        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",

        height=410,

        bargap=0.35,

        margin=dict(
            l=30,
            r=25,
            t=50,
            b=40
        ),

        font=dict(
            color="#102b46",
            size=16
        ),

        xaxis=dict(
            title=dict(
                text="User Segments",
                font=dict(
                    size=17,
                    color="#102b46"
                )
            ),
            tickfont=dict(
                size=17,
                color="#102b46"
            ),
            showgrid=False,
            automargin=True
        ),

        yaxis=dict(
            title=dict(
                text="Number of Users",
                font=dict(
                    size=17,
                    color="#102b46"
                )
            ),
            tickfont=dict(
                size=15,
                color="#30475d"
            ),
            range=[0, counts.max() * 1.22],
            gridcolor="#d4e1eb",
            automargin=True
        ),

        hoverlabel=dict(
            bgcolor="#102b46",
            font_color="#ffffff",
            font_size=15
        ),

        showlegend=False
    )


    st.plotly_chart(
        fig2,
        use_container_width=True,
        theme=None,
        config={"displayModeBar": False}
    )


    # =================================================
    # CSV RAPORU
    # =================================================

    report = pd.DataFrame({

        "Cluster": [cluster],
        "Segment": [name],
        "Likes and Reactions": [likes],
        "Weekday Online Time": [weekday],
        "Weekend Online Time": [weekend],
        "CTR (%)": [ctr],
        "Behavioral Profile": [segment["behavior"]],
        "Marketing Strategy": [segment["strategy"]],
        "Suggested Channel": [segment["channel"]]

    })


    csv = report.to_csv(
        index=False
    ).encode("utf-8-sig")


    left, middle, right = st.columns([1, 2, 1])

    with middle:

        st.download_button(
            label="↓  Download Analysis Report",
            data=csv,
            file_name="SegmentIQ_Analysis.csv",
            mime="text/csv",
            use_container_width=True
        )


# =====================================================
# MODEL BİLGİLERİ
# =====================================================

st.markdown("<br>", unsafe_allow_html=True)


with st.expander("About the Machine Learning Model"):

    st.markdown("""
**Algorithm:** K-Means Clustering

**Learning Type:** Unsupervised Machine Learning

**Training Dataset:** 1,000 User Profiles

**Number of Clusters:** 5

**Silhouette Score:** 0.2038

**Preprocessing:** StandardScaler

**Behavioral Features**

- Likes and Reactions
- Weekday Online Time
- Weekend Online Time
- Click-Through Rate

The model assigns users to their nearest behavioral cluster.

The silhouette score indicates limited separation between
segments. Results should be interpreted as exploratory
behavioral profiles.

Marketing recommendations are illustrative suggestions
and have not been validated through campaign experiments.
""")


# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="footer">
<div class="footer-tech">
K-Means Clustering &nbsp; • &nbsp; Machine Learning &nbsp; • &nbsp; Behavioral Analytics
</div>
<div class="footer-role">DATA SCIENTIST</div>
<div class="footer-name">Önder Coşkun</div>
<div class="footer-copy">
© 2026 SegmentIQ &nbsp; | &nbsp; Behavioral Intelligence
</div>
</div>
""", unsafe_allow_html=True)