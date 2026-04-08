# Student Feedback Analyser - QNLP Major Project

This project uses Quantum Natural Language Processing (QNLP) techniques to analyze student feedback.
It features a React Frontend and a FastAPI Backend powered by PennyLane (Quantum Machine Learning).

## Prerequisites
- Node.js (v16+)
- Python (v3.10+)

## Installation
1.  **Backend**:
    ```bash
    cd server
    pip install -r requirements.txt
    ```
2.  **Frontend**:
    ```bash
    cd client
    npm install
    ```

## Running the Project
You need to run both the backend and frontend servers.

### Method 1: Using the Script (Windows)
Double-click `run_project.bat`.

### Method 2: Manual
**Terminal 1 (Backend)**
```bash
cd server
uvicorn main:app --reload
```
The API will start at `http://127.0.0.1:8000`.

**Terminal 2 (Frontend)**
```bash
cd client
npm run dev
```
The App will start at `http://localhost:5173`.

## Features
-   **CSV Upload**: Analysis of bulk feedback.
-   **Quantum Processing**: Text is converted to quantum states and processed via a Variational Quantum Circuit (VQC).
-   **Dashboard**: Visual breakdown of Positive/Negative sentiment.

## Project Structure
-   `server/qnlp_model.py`: Quantum Circuit definitions (PennyLane).
-   `server/main.py`: API endpoints.
-   `client/src/App.jsx`: Main UI Logic.
