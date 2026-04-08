# Student Feedback Analyser - QNLP Project Plan

## 1. Project Overview
**Objective**: Build a web application that analyzes student feedback from a CSV file using Quantum Natural Language Processing (QNLP) techniques.
**Target Audience**: College Faculty/Admin (Final Year Project).

## 2. Technology Stack
- **Frontend**: React (Vite) + TailwindCSS (for a premium, modern look).
- **Backend**: Python (FastAPI).
- **Quantum Framework**: PennyLane (excellent for Quantum Machine Learning) or Qiskit.
- **Data Processing**: Pandas, NLTK/Spacy.

## 3. Architecture
1.  **User Interface**:
    -   Professional landing page.
    -   File Upload Zone (Drag & Drop CSV).
    -   Dashboard:
        -   Sentiment Analysis (Positive/Negative/Neutral).
        -   Topic Modeling (What are students complaining/praising about?).
        -   Quantum Circuit Visualization (To show external examiners "it is quantum").
2.  **Backend Pipeline**:
    -   `POST /upload`: Receives CSV.
    -   **Preprocessing**: Cleaning text, tokenization.
    -   **Encoding**: Converting text data into quantum states (Angle Embedding or Amplitude Embedding).
    -   **VQC (Variational Quantum Circuit)**: The "Neural Network" of the quantum world.
    -   **Measurement**: Decoding quantum output to sentiment class.
    -   Return JSON response.
3.  **Visualization**:
    -   Charts for feedback distribution.
    -   Interactive list of feedback with assigned tags.

## 4. Implementation Steps
1.  **Setup**: Initialize Frontend (`client`) and Backend (`server`) folders.
2.  **Backend Base**: Create FastAPI app and CSV parsing logic.
3.  **QNLP Model**:
    -   Build a simple Quantum Circuit in PennyLane.
    -   Train/Mock the weights (Training a full QNLP model takes time, for a project demo we might use a pre-trained approach or a hybrid classical-quantum loop).
4.  **Frontend MVP**: File upload & result display.
5.  **Polish**: Animations, "Quantum" aesthetic (glowing effects), animations.

## 5. QNLP Specifics (The "Major Project" Factor)
To make this stand out:
-   We will likely use a **Bag-of-Words** to **Angle Embedding** approach, feeding into a **Strongly Entangling Layer** circuit.
-   We will calculate **Sentiment Scores**.

## 6. Directory Structure
```
/QNLP
  /client (React)
  /server (FastAPI)
  /data (Sample CSVs)
  README.md
```
