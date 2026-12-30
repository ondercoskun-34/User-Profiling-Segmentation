# ◈ SegmentIQ — User Profiling & Segmentation

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)

An interactive machine learning application for user profiling,
behavioral segmentation and advertising engagement analysis.

## 📌 Project Overview

SegmentIQ groups users according to their online behavior,
social engagement and advertising interactions.

The project applies unsupervised machine learning techniques
to identify behavioral patterns and support the exploration
of personalized marketing strategies.

## 🎯 Project Objectives

- Analyze online user behavior.
- Identify behavioral user segments.
- Compare clustering algorithms.
- Evaluate clustering quality.
- Develop an interactive Streamlit application.
- Provide segment-based marketing suggestions.

## 📊 Dataset

The dataset contains 1,000 user profiles and 16 original features.

Four behavioral features were selected for clustering.

| Feature | Description |
|---|---|
| Likes and Reactions | Number of likes and reactions |
| Time Spent Online (hrs/weekday) | Weekday online activity |
| Time Spent Online (hrs/weekend) | Weekend online activity |
| Click-Through Rates (CTR) | Advertising click-through rate |

## 🔍 Project Workflow

### 1. Exploratory Data Analysis

- Dataset inspection
- Missing value analysis
- Duplicate record analysis
- Descriptive statistics

### 2. Data Preprocessing

- Behavioral feature selection
- Feature scaling with StandardScaler

### 3. Machine Learning

- K-Means Clustering
- Elbow Method
- Yellowbrick
- Hierarchical Clustering
- Agglomerative Clustering
- DBSCAN

### 4. Model Evaluation

- Silhouette Score
- Cluster distribution analysis
- Cluster visualization
- Behavioral segment interpretation

### 5. Deployment

- Model serialization with Joblib
- Interactive Streamlit interface
- Behavioral analytics dashboard

## 📈 Model Performance

| Algorithm | Clusters | Silhouette Score |
|---|---:|---:|
| K-Means | 5 | 0.2038 |
| Agglomerative Clustering | 5 | 0.1516 |
| DBSCAN | 35 | Not calculated |

The Elbow Method suggested five clusters.

Although eight clusters achieved the highest silhouette
score among the tested configurations, five clusters were
selected to provide simpler and more interpretable profiles.

DBSCAN identified 731 users as noise under the tested
parameter configuration.

K-Means was selected for the application because it achieved
a higher silhouette score than five-cluster Agglomerative
Clustering and supports assignment of new users.

## 👥 User Segments

| Cluster | Segment | Users |
|---|---|---:|
| 0 | Selective Clickers | 161 |
| 1 | Social Enthusiasts | 222 |
| 2 | Weekend Responders | 213 |
| 3 | Active Browsers | 202 |
| 4 | Low Engagement Users | 202 |
| | **Total** | **1,000** |

### Cluster 0 — Selective Clickers

Users with relatively low social engagement and
comparatively high advertising click-through rates.

### Cluster 1 — Social Enthusiasts

Users with the highest average number of likes and reactions.

### Cluster 2 — Weekend Responders

Users with high weekend activity and the highest
average advertising click-through rate.

### Cluster 3 — Active Browsers

Users with the longest average online activity and
relatively low advertising engagement.

### Cluster 4 — Low Engagement Users

Users with the lowest average weekday activity and
advertising click-through rate.

## 📊 Cluster Averages

| Cluster | Likes | Weekday Hours | Weekend Hours | CTR |
|---|---:|---:|---:|---:|
| 0 | 2,205 | 3.79 | 3.22 | 16.11% |
| 1 | 7,780 | 2.91 | 2.83 | 15.08% |
| 2 | 4,636 | 1.83 | 6.04 | 17.77% |
| 3 | 5,634 | 3.90 | 6.30 | 8.94% |
| 4 | 3,908 | 1.60 | 4.44 | 4.95% |

## 💻 Application Features

- Interactive behavioral data entry
- Real-time cluster assignment
- Sample user profiles
- Personalized behavioral insights
- Segment-based marketing suggestions
- Interactive radar chart
- User and segment comparison
- Cluster distribution visualization
- Downloadable CSV analysis reports

## 🖼️ Application Preview

![SegmentIQ Dashboard](dashboard.png)

![SegmentIQ Analysis](analysis.png)

## 🛠️ Technologies

| Technology | Purpose |
|---|---|
| Python | Programming |
| Pandas | Data analysis |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| SciPy | Hierarchical clustering |
| Yellowbrick | Elbow visualization |
| Plotly | Interactive charts |
| Joblib | Model serialization |
| Streamlit | Web application |

## 📂 Project Structure

```text
User-Profiling-Segmentation/
│
├── app.py
├── model.pkl
├── scaler.pkl
├── columns.pkl
├── user_profiles_for_ads.csv
├── 9-UserProfilingSegmentation.ipynb
├── requirements.txt
├── README.md
├── dashboard.png
└── analysis.png
```

## ⚙️ Installation

Clone the repository.

```bash
git clone https://github.com/ondercoskun-34/User-Profiling-Segmentation.git
```

Navigate to the project directory.

```bash
cd User-Profiling-Segmentation
```

Install application dependencies.

```bash
pip install -r requirements.txt
```

Run the application.

```bash
streamlit run app.py
```

The notebook additionally requires Matplotlib, Seaborn,
SciPy, Yellowbrick and Jupyter.

## 🚀 Live Application

[Launch SegmentIQ](YOUR_STREAMLIT_URL)

## 💡 Business Applications

- Customer behavior analysis
- Audience segmentation
- Personalized advertising
- Digital marketing research
- User engagement analysis
- Campaign planning

## ⚠️ Model Limitations

The silhouette score indicates limited separation between
the identified clusters.

The application provides exploratory user profiles and
illustrative marketing recommendations.

The recommendations have not been validated through
real-world advertising experiments.

## 👨‍💻 Author

**Önder Coşkun**

Data Scientist

[GitHub Profile](https://github.com/ondercoskun-34)

---

Machine Learning • Behavioral Analytics • User Segmentation