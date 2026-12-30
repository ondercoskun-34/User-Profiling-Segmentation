<div align="center">

# 📊 SegmentIQ
### User Profiling & Behavioral Segmentation

AI-Powered Behavioral Analytics and User Segmentation Platform

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)

[![Live Application](https://img.shields.io/badge/Live_Application-SegmentIQ-00897B?style=for-the-badge&logo=streamlit&logoColor=white)](https://segmentiq-ondercoskun.streamlit.app/)

</div>

---

## 📌 Project Overview

SegmentIQ is an interactive machine learning application designed
to analyze online user behavior and identify behavioral segments
using unsupervised learning techniques.

The project explores user engagement, online activity and
advertising interactions to support personalized marketing
strategies and audience analysis.

An interactive Streamlit dashboard enables users to explore
behavioral profiles, compare segment characteristics and
download personalized analysis reports.

---

## 📊 Project Highlights

| Metric | Value |
|---|---:|
| Total User Profiles | 1,000 |
| Original Features | 16 |
| Selected Behavioral Features | 4 |
| Clustering Algorithms | 3 |
| Selected Clusters | 5 |
| Silhouette Score | 0.2038 |
| Selected Model | K-Means |

---

## 🖥️ Application Preview

### User Profiling Dashboard

![SegmentIQ Dashboard](dashboard.png)

### Behavioral Analysis and Segmentation Results

![Behavioral Analysis](analysis.png)

### Interactive Analytics and Segment Distribution

![Segment Distribution](analysis1.png)

---

## 🎯 Project Objectives

- Analyze online user behavior.
- Identify users with similar behavioral characteristics.
- Evaluate different clustering algorithms.
- Determine a suitable number of user segments.
- Explore personalized marketing strategies.
- Develop an interactive machine learning application.

---

## 📂 Dataset

The dataset contains 1,000 user profiles and 16 original features,
including demographic information, online activity and advertising
interactions.

Four behavioral features were selected for the clustering model.

| Feature | Description |
|---|---|
| Likes and Reactions | Number of likes and reactions |
| Time Spent Online (hrs/weekday) | Weekday online activity |
| Time Spent Online (hrs/weekend) | Weekend online activity |
| Click-Through Rates (CTR) | Advertising click-through rate |

**Dataset:** [user_profiles_for_ads.csv](user_profiles_for_ads.csv)

---

## 🔍 Project Workflow

### 1. Exploratory Data Analysis

- Dataset inspection
- Missing value analysis
- Duplicate record analysis
- Descriptive statistics
- Feature selection

### 2. Data Preprocessing

- Behavioral feature selection
- Feature scaling using StandardScaler

### 3. Machine Learning

- K-Means Clustering
- Elbow Method
- Yellowbrick
- Hierarchical Clustering
- Dendrogram
- Agglomerative Clustering
- DBSCAN Clustering

### 4. Model Evaluation

- Silhouette Score
- Cluster distribution analysis
- Cluster visualization
- Behavioral profile interpretation
- Model comparison and selection

### 5. Model Deployment

- Model serialization using Joblib
- Streamlit web application
- Interactive Plotly visualizations
- Downloadable CSV reports

---

## 📈 Model Performance

| Algorithm | Number of Clusters | Silhouette Score |
|---|---:|---:|
| **K-Means** | **5** | **0.2038** |
| Agglomerative Clustering | 5 | 0.1516 |
| DBSCAN | 35 | Not calculated |

### Cluster Selection

The Elbow Method suggested five clusters.

Eight clusters achieved the highest Silhouette Score of 0.2267
among the tested configurations. Five clusters were selected
to provide simpler and more interpretable behavioral profiles.

### DBSCAN Evaluation

DBSCAN identified 35 clusters and classified 731 users
(73.1%) as noise under the tested parameters.

The high proportion of unassigned observations limited its
suitability for this application.

### Selected Model

K-Means was selected for deployment based on its performance
relative to five-cluster Agglomerative Clustering, interpretability
and ability to assign new users to existing clusters.

---

## 👥 User Segments

| Cluster | User Segment | Users | Percentage |
|---|---|---:|---:|
| 0 | Selective Clickers | 161 | 16.1% |
| 1 | Social Enthusiasts | 222 | 22.2% |
| 2 | Weekend Responders | 213 | 21.3% |
| 3 | Active Browsers | 202 | 20.2% |
| 4 | Low Engagement Users | 202 | 20.2% |
| | **Total** | **1,000** | **100%** |

### 🔵 Cluster 0 — Selective Clickers

Users with relatively low social engagement and comparatively
high advertising click-through rates.

**Suggested Strategy:** Personalized advertisements and
relevant product recommendations.

### 🟣 Cluster 1 — Social Enthusiasts

Users with the highest average number of likes and reactions.

**Suggested Strategy:** Interactive content, community campaigns
and social media promotions.

### 🟢 Cluster 2 — Weekend Responders

Users with high weekend activity and the highest average
advertising click-through rate.

**Suggested Strategy:** Weekend campaigns, special offers
and personalized advertisements.

### 🟠 Cluster 3 — Active Browsers

Users with the longest average online activity and relatively
low advertising click-through rates.

**Suggested Strategy:** Educational videos, informative content
and brand awareness campaigns.

### 🔴 Cluster 4 — Low Engagement Users

Users with the lowest average weekday activity and advertising
click-through rate.

**Suggested Strategy:** Re-engagement campaigns and
introductory offers.

---

## 📉 Behavioral Segment Averages

| Cluster | Likes | Weekday Hours | Weekend Hours | CTR |
|---|---:|---:|---:|---:|
| 0 | 2,205 | 3.79 | 3.22 | 16.11% |
| 1 | 7,780 | 2.91 | 2.83 | 15.08% |
| 2 | 4,636 | 1.83 | 6.04 | 17.77% |
| 3 | 5,634 | 3.90 | 6.30 | 8.94% |
| 4 | 3,908 | 1.60 | 4.44 | 4.95% |

---

## 🚀 Application Features

- Interactive user data entry
- Five predefined sample user profiles
- Real-time behavioral segmentation
- Color-coded segment results
- Behavioral insights
- Segment-based marketing suggestions
- Interactive radar charts
- User and segment average comparisons
- Cluster distribution visualization
- Training data range warnings
- Downloadable CSV analysis reports
- Responsive dashboard design

---

## 🧪 Sample Input

| Feature | Example Value |
|---|---:|
| Likes and Reactions | 4,636 |
| Weekday Online Time | 1.83 hours |
| Weekend Online Time | 6.04 hours |
| Click-Through Rate | 17.77% |

### Expected Result

**Cluster 2 — Weekend Responders**

This segment demonstrates high weekend activity and the
highest average advertising click-through rate.

---

## 🛠️ Technologies

| Technology | Purpose |
|---|---|
| Python | Programming |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning and preprocessing |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| SciPy | Hierarchical clustering |
| Yellowbrick | Elbow visualization |
| Plotly | Interactive charts |
| Joblib | Model serialization |
| Streamlit | Web application |
| HTML & CSS | User interface design |

---

## 📁 Project Structure

```text
User-Profiling-Segmentation/
│
├── 9-UserProfilingSegmentation.ipynb
├── app.py
├── model.pkl
├── scaler.pkl
├── columns.pkl
├── user_profiles_for_ads.csv
├── requirements.txt
├── README.md
├── dashboard.png
├── analysis.png
└── analysis1.png
```

---

## ⚙️ Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/ondercoskun-34/User-Profiling-Segmentation.git
```

### 2. Navigate to the project directory

```bash
cd User-Profiling-Segmentation
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

The Jupyter Notebook additionally requires Matplotlib,
Seaborn, SciPy, Yellowbrick and Jupyter.

---

## 💼 Business Applications

- Customer behavior analysis
- Audience segmentation
- Personalized advertising
- Digital marketing research
- User engagement analysis
- Customer retention strategies
- Campaign planning

---

## ⚠️ Model Limitations

The Silhouette Score indicates limited separation between
the identified behavioral segments.

The application provides exploratory user profiles.
Marketing recommendations are illustrative and have not
been validated through real-world advertising experiments.

---

## 🔗 Project Links

- [Live Streamlit Application](https://segmentiq-ondercoskun.streamlit.app/)
- [GitHub Repository](https://github.com/ondercoskun-34/User-Profiling-Segmentation)
- [Jupyter Notebook](9-UserProfilingSegmentation.ipynb)
- [Dataset](user_profiles_for_ads.csv)

---

<div align="center">

## 👨‍💻 Author

### Önder Coşkun

**Data Scientist**

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/ondercoskun-34)

Machine Learning • Data Science • Behavioral Analytics

</div>
