<<<<<<< HEAD
# SpamGuard Pro | Advanced AI Intel Dashboard

SpamGuard Pro is a professional-grade, high-performance spam detection platform. It features an enterprise-ready architecture and is designed for **Zero-Configuration Portability**.

## 🚀 "Plug-and-Play" Guarantee

This project is built for **zero manual setup**. When you download this repository, the system handles all AI environment configurations, file path resolutions, and data downloads automatically upon startup.

## 📁 System Architecture

```text
spamproject/
├── ml_engine/           # Dedicated ML Service Module
│   ├── models/          # Native JSON & Bio-artifacts
│   ├── pipelines.py     # NLP Preprocessing (Lemmatizer)
│   └── services.py      # Inference Engine (Singleton)
├── spamapp/             # Web Application Logic
│   ├── apps.py          # Auto-Downloader (Self-Healing)
│   ├── models.py        # Persistence (ClassificationLog)
│   └── views.py         # Dashboard & REST API Views
└── templates/           # Pro UI Designs (Glassmorphism Pro)
```

## 🛠️ One-Click Setup

To run the project on any machine, simply follow these steps:

### Windows
1.  **Double-click** `quickstart.bat`.
2.  Open `http://127.0.0.1:8000/` in your browser.

### Linux / macOS
1.  Run `chmod +x setup.sh`
2.  Run `./setup.sh`
3.  Open `http://127.0.0.1:8000/` in your browser.

## 📡 REST API Documentation

### 1. Classify Message
- **Endpoint**: `POST /api/classify/`
- **Body**: `{"message": "Your text here"}`
- **Response**:
  ```json
  {
    "status": "success",
    "prediction": "Spam Mail Detected",
    "confidence": "98.5%",
    "log_id": 42
  }
  ```

### 2. Get Intelligence History
- **Endpoint**: `GET /api/classify/`
- **Response**: List of recent classifications.

## 🧠 Technologies Used
- **AI Core**: XGBoost (Native JSON), Scikit-Learn
- **NLP**: NLTK (Lemmatization, Stopwords)
- **Backend**: Django, Django REST Framework (DRF)
- **UI Architecture**: CSS3 Glassmorphism, Inter Fonts
=======
# Proffessional-Spam-Email-Classsification-System
>>>>>>> 2505ea79c12628d68e66f8fb09887f6d31775d42
