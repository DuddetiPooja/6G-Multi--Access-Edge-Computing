# 📡 6G Multi-Access Edge Computing – MEC Mobility Predictor

A **Flask** web app that simulates **proactive mobility prediction** in a **6G Multi-Access Edge Computing (MEC)** network. It predicts where a user's device will be in the next 5 seconds and decides whether to hand it off to a **ground base station** or a **LEO satellite**. Every decision is logged in a simulated **DAG ledger** for security.

🔗 **Live Demo:** [sixg-multi-access-edge-computing.onrender.com](https://sixg-multi-access-edge-computing.onrender.com)

> ⏳ **Note:** The app is hosted on Render's free plan, so the first load can take up to a minute.

---

## 🎯 How It Works

1. Click **Trigger Prediction**, or turn on **Automatic Simulation** (runs every 3 seconds).
2. The app creates a user's current position, speed and direction.
3. The **Mobility Prediction Algorithm** estimates the position 5 seconds later using **distance = speed × time**.
4. If the predicted position leaves the ground cell's range, the user is handed off to a **LEO satellite**. Otherwise they stay on the **ground base station**.
5. The **Resource Allocation** step decides whether to scale to a satellite or optimize the local network, based on load.
6. Every decision is saved in the **DAG ledger** with a security hash and shown in the history table.

---

## ✨ Features

- 🗺️ **Live map** showing the current position (blue) and predicted position (orange) on a 100 m × 100 m grid
- 🔮 **Mobility prediction** for the next 5 seconds, with velocity
- 🛰️ **Smart handoff** between ground base stations and LEO satellites
- ⚙️ **Resource allocation** based on network load
- 🔐 **Simulated DAG ledger** that logs every action with a hash
- 🔁 **Automatic simulation** mode
- 📋 **Orchestration history** table (latest 50 entries)
- 🗄️ **SQLite database** that stores movement history and ledger entries
- 🌙 Dark, modern dashboard design

---

## 🧠 Core Algorithms

| Algorithm | What it does |
|-----------|--------------|
| **Mobility Prediction (MPA)** | Predicts the user's next position from speed and direction |
| **Resource Allocation** | Chooses between ground and satellite resources based on load |
| **DAG Consensus Log** | Records each decision in a lightweight ledger |

> ℹ️ This project is a **simulation**. Positions, speed and load are randomly generated to show how the system would behave in a real 6G network.

---

## 🛠️ Built With

| Technology | Purpose |
|------------|---------|
| **Python** | Programming language |
| **Flask** | Web framework and REST API |
| **Flask-SQLAlchemy** | ORM for the database |
| **SQLite** | Database |
| **HTML, CSS, JavaScript** | Dashboard frontend |
| **Bootstrap 5** | Layout and styling |
| **Font Awesome** | Icons |
| **Gunicorn** | Production server |
| **Render** | Cloud hosting |

---

## 🔗 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Opens the dashboard |
| `POST` | `/api/predict` | Runs one prediction and returns the movement, decision and status |

---

## 📁 Folder Structure

```
6G-Multi--Access-Edge-Computing/
└── Proactive_MEC/
    ├── app.py               # Flask app: models, algorithms and routes
    ├── requirements.txt     # Python packages
    ├── templates/
    │   └── index.html       # Dashboard page
    └── instance/
        └── mec_survey.db    # SQLite database
```

---

## 🚀 Run Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/DuddetiPooja/6G-Multi--Access-Edge-Computing.git
   ```
2. Open the project folder:
   ```bash
   cd 6G-Multi--Access-Edge-Computing/Proactive_MEC
   ```
3. Install the packages:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   python app.py
   ```
5. Open `http://localhost:5000` in your browser.

> ⚠️ You need **Python 3** installed.

---

## 🔮 Future Improvements

- Replace the simulated prediction with a real **LSTM** model trained on movement data
- Track several users at the same time
- Show real network metrics such as latency and CPU load on the dashboard
- Add charts of prediction accuracy over time

---

## 👩‍💻 Author

**Duddeti Pooja**
- GitHub: [@DuddetiPooja](https://github.com/DuddetiPooja)

---

⭐ If you found this project useful, consider giving it a star!
