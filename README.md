# Smart Traffic and Public Space Management Platform

**Academic Final-Year Engineering (BE) Project**

This repository contains the complete implementation for the "Smart Traffic and Public Space Management Platform", specifically tailored for Nashik City. The platform is designed to process recorded video feeds, run AI/ML models to analyse traffic congestion and crowd density, and serve real-time dashboards for both government authorities and citizens.

## 🎯 Project Overview

This system acts as a centralised intelligence hub comprising two core engines:
1. **ITME (Intelligent Traffic Management Engine):** Uses computer vision (YOLOv11 + ByteTrack) to detect vehicles, calculate traffic density, and uses XGBoost to predict congestion levels.
2. **IPSME (Intelligent Public Space Management Engine):** Uses computer vision to monitor crowds in public spaces (e.g., Goda Ghat, Panchavati), calculating density and using Random Forest to estimate stampede risks.

## 🏗️ Architecture

The system follows a modular, decoupled architecture suitable for an academic final-year project:

- **Frontend:** React.js + Vite, providing role-based dashboards (Government vs. Citizen).
- **Backend:** FastAPI (Python), serving RESTful endpoints and handling business logic.
- **Database:** PostgreSQL with PostGIS extension for spatial data storage (locations, routes).
- **AI Engine:** A shared computer vision pipeline using OpenCV for frame extraction and Ultralytics (YOLOv11 + ByteTrack) for object detection and tracking.
- **ML Module:** Scikit-learn and XGBoost for training predictive models using synthetic historical data.

---

## 🚀 Setup Instructions

Follow these steps to run the project locally on your machine.

### Prerequisites
- Python 3.11+
- Node.js 18+ (and npm)
- PostgreSQL (with PostGIS extension enabled)

### 1. Database Setup
1. Install PostgreSQL and create a database named `nashik_smart_city`.
2. Enable the PostGIS extension:
   ```sql
   CREATE EXTENSION postgis;
   ```
3. Copy the `.env.example` file to `.env` in the `config/` directory and update the `DATABASE_URL` with your credentials:
   ```env
   DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/nashik_smart_city
   ```

### 2. Backend Setup
1. Navigate to the `backend/` directory:
   ```bash
   cd backend
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # Windows:
   .\venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the FastAPI server:
   ```bash
   uvicorn app.main:app --reload
   ```
   *The API will be available at `http://localhost:8000/docs`.*

### 3. Frontend Setup
1. Open a new terminal and navigate to the `frontend/` directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the Vite development server:
   ```bash
   npm run dev
   ```
   *The frontend will be available at `http://localhost:5173`.*

### 4. AI & ML Setup (Optional for Demo)
If you wish to run the AI pipelines or train the ML models:
1. Navigate to the root directory and activate your Python environment.
2. Install AI/ML requirements:
   ```bash
   pip install -r ai_engine/requirements.txt
   pip install -r ml/requirements.txt
   ```
3. Run the synthetic data generator to create training data:
   ```bash
   python scripts/generate_synthetic_data.py
   ```
4. Train the models:
   ```bash
   python ml/training/traffic_trainer.py
   python ml/training/crowd_trainer.py
   ```

---

## 👤 Default User Accounts (Mock)

For the purpose of the project demonstration, you can log in to the frontend using the following roles (once you have seeded the database):

- **Admin/Government:** `admin` / `admin123`
- **Citizen:** `citizen` / `citizen123`

---

## 📝 Academic Notes for Viva/Presentation

- **Why FastAPI?** Chosen for its extreme speed (ASGI), automatic Swagger UI generation, and native asynchronous support.
- **Why PostgreSQL + PostGIS?** Required for spatial data handling (e.g., coordinates of traffic junctions in Nashik, calculating distances for routing).
- **Why YOLOv11 & ByteTrack?** State-of-the-art in object detection; ByteTrack is excellent at keeping track of objects (vehicles/people) across frames even with occlusions.
- **Why XGBoost?** Highly efficient and accurate for structured tabular data (like our traffic features).

## 📄 License
This is an academic project.
