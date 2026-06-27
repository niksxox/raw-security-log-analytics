# 🛡️ Raw Security Log Analytics

A scalable cybersecurity log analytics pipeline built using **Python**, **Elasticsearch**, **Kibana**, and **Docker** to ingest, process, and visualize millions of security events.

This project simulates an enterprise-grade Security Information and Event Management (SIEM) workflow by randomly sampling **1 million security logs** from a public dataset containing over **6 million cybersecurity events**.

---

## 📖 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Dataset](#-dataset)
- [Generate 1 Million Logs](#-generate-1-million-logs)
- [Run Elasticsearch & Kibana](#-run-elasticsearch--kibana)
- [Index Logs](#-index-logs)
- [View in Kibana](#-view-in-kibana)
- [Future Improvements](#-future-improvements)
- [License](#-license)

---

# ✨ Features

✔ Randomly samples **1,000,000** logs from a **6M+** record dataset

✔ Automated Python ingestion pipeline

✔ Elasticsearch indexing

✔ Kibana dashboard visualization

✔ Dockerized deployment

✔ Enterprise-scale cybersecurity log simulation

✔ Easy to extend for SIEM and SOC projects

---

# 🛠 Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Data Processing |
| Pandas | Log Sampling |
| Elasticsearch | Search & Analytics |
| Kibana | Visualization |
| Docker | Containerization |
| Docker Compose | Service Orchestration |

---

# 📂 Project Structure

```text
raw-security-log-analytics/
│
├── dashboards/
│
├── sample_logs/
│     ├── Raw Logs.csv           # Download manually from Kaggle
│     └── security_logs.csv      # Generated automatically
│
├── ingestor.py
├── ingest_to_elasticsearch.py
├── docker-compose.yml
├── requirements.txt
├── .gitignore
└── README.md
```

---

# 🚀 Getting Started

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/niksxox/raw-security-log-analytics.git

cd raw-security-log-analytics
```

---

## 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 📥 Dataset

The original dataset is **not included** in this repository because GitHub has file size limitations.

Download the dataset from Kaggle:

🔗 https://www.kaggle.com/datasets/aryan208/cybersecurity-threat-detection-logs

After downloading, place the file inside:

```text
sample_logs/

└── Raw Logs.csv
```

---

# ⚡ Generate 1 Million Logs

The project includes a custom Python ingestor that randomly samples **1 million** logs from the original **6 million+** records.

Run:

```bash
python ingestor.py
```

This automatically creates:

```text
sample_logs/

└── security_logs.csv
```

This generated dataset will be used for Elasticsearch indexing.

---

# 🐳 Run Elasticsearch & Kibana

Start the Docker containers:

```bash
docker compose up -d
```

Verify the containers are running:

```bash
docker ps
```

---

# 📊 Index Logs

Once Elasticsearch is running, index the generated logs:

```bash
python ingest_to_elasticsearch.py
```

---

# 📈 View in Kibana

Open Kibana in your browser:

```text
http://localhost:5601
```

Create an index pattern:

```text
security_logs
```

Explore the indexed security events using Kibana dashboards.

---

# 📊 Workflow

```text
Raw Dataset (6M Logs)
          │
          ▼
   Python Ingestor
(Randomly selects 1M Logs)
          │
          ▼
 security_logs.csv
          │
          ▼
 Elasticsearch
          │
          ▼
      Kibana
```

---

# 🚀 Future Improvements

- Filebeat Integration

- Logstash Pipelines

- Kafka Streaming

- Threat Intelligence Enrichment

- SIEM Alerting

- ML-Based Anomaly Detection

- Real-time Log Monitoring

- GeoIP Visualization

