import pennylane as qml
from pennylane import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
import pickle
import os

# Define number of qubits and layers
n_qubits = 4
n_layers = 2
dev = qml.device("default.qubit", wires=n_qubits)

# Pre-trained weights would be loaded here. 
# For this project setup, we initialize random weights for demonstration.
weights = np.random.uniform(0, 2 * np.pi, (n_layers, n_qubits, 3))

@qml.qnode(dev)
def qnlp_circuit(features, weights):
    """
    Quantum Circuit for NLP Classification.
    1. Embeds classical features (text vector) into quantum state using AngleEmbedding.
    2. Applies a Variational Circuit (StronglyEntanglingLayers).
    3. Measures expectation value to get sentiment score.
    """
    # Pad features if they are less than n_qubits, or slice if more
    # We use size=n_qubits for Rotation embedding
    
    qml.AngleEmbedding(features=features, wires=range(n_qubits), rotation='X')
    qml.StronglyEntanglingLayers(weights=weights, wires=range(n_qubits))
    
    return qml.expval(qml.PauliZ(0))

class QNLPModel:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(max_features=n_qubits, stop_words='english')
        self.is_fitted = False

    def preprocess(self, texts):
        if not self.is_fitted:
            # In a real app, load a saved vectorizer
            vectors = self.vectorizer.fit_transform(texts)
            self.is_fitted = True
        else:
            vectors = self.vectorizer.transform(texts)
        
        # Convert to dense array and normalize to [0, PI] for rotation embedding
        dense_vectors = vectors.toarray()
        # Scale to 0-PI
        scaled_features = dense_vectors * np.pi 
        return scaled_features

    def predict(self, texts):
        features = self.preprocess(texts)
        predictions = []
        
        for f in features:
            # Ensure feature size matches qubits
            if len(f) < n_qubits:
                 f = np.pad(f, (0, n_qubits - len(f)), 'constant')
            
            # Run Quantum Circuit
            expectation = qnlp_circuit(f[:n_qubits], weights)
            
            # Interpret result: -1 to 1. 
            # < 0 : Negative, > 0 : Positive
            sentiment = "Positive" if expectation > 0 else "Negative"
            confidence = float(np.abs(expectation))
            
            predictions.append({
                "sentiment": sentiment,
                "score": confidence,
                "quantum_expectation": float(expectation)
            })
            
        return predictions

# Singleton instance
model = QNLPModel()
