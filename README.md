# 📊 LLM-Powered Anomaly Detection (MongoDB + LLM)

Detect anomalies in IoT/time-series data using **MongoDB aggregation ($setWindowFields)** and generate **root-cause analysis with LLM**.

---

## 🚀 Features

* 📈 Rolling avg + std using MongoDB window functions
* ⚠️ Z-score based anomaly detection
* 🧠 LLM-generated root cause analysis
* 💾 Stores reports back in MongoDB

---

## 📁 Project Structure

```
llm-anomaly-mongodb/
│
├── app/
│   ├── detector.py
│   ├── llm_report.py
│   ├── db.py
│   └── config.py
│
├── data/
├── requirements.txt
├── .env
└── main.py
```

---

## ⚙️ Setup

### 1. Clone repo

```
git clone https://github.com/<your-username>/llm-anomaly-mongodb.git
cd llm-anomaly-mongodb
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Add environment variables

Create `.env`:

```
MONGO_URI=your_mongodb_uri
OPENAI_API_KEY=your_openai_key
```

---

## ▶️ Run

```
python main.py
```

Enter:

```
device_id
```

---

## 💡 How it Works

1. Fetch device data from MongoDB
2. Compute rolling avg & std
3. Calculate z-score
4. Filter anomalies
5. Send anomalies to LLM
6. Generate root-cause report
7. Store report in MongoDB

---

## 🧪 Example Use Case

Smart factory:

* Detect temperature spikes
* Identify abnormal sensor behavior
* Auto-generate failure analysis

---

## 🛠 Tech Stack

* Python
* MongoDB (Aggregation Pipeline)
* OpenAI / LLM

---

## ⚠️ Limitations

* No dashboard yet
* No real-time streaming
* Basic threshold-based detection

---

## 🔥 Future Improvements

* Stream processing (Kafka)
* Dashboard (Streamlit)
* Docker deployment
* RAG for historical analysis

---

## 📜 License

MIT
