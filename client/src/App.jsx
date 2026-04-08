import React, { useState } from 'react';
import FileUpload from './components/FileUpload';
import ResultsDashboard from './components/ResultsDashboard';
import { Atom, Download } from 'lucide-react';

function App() {
  const [results, setResults] = useState(null);

  const downloadSample = () => {
    const csvContent = "data:text/csv;charset=utf-8,ID,Feedback\n1,The professors are extremely knowledgeable and helpful.\n2,The canteen food is terrible and hygiene is poor.\n3,I love the quantum computing curriculum it is very modern.\n4,Library hours should be extended during exams.\n5,The labs are well equipped but the software is outdated.";
    const encodedUri = encodeURI(csvContent);
    const link = document.createElement("a");
    link.setAttribute("href", encodedUri);
    link.setAttribute("download", "sample_feedback.csv");
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  return (
    <div className="min-h-screen bg-quantum-900 text-white font-sans selection:bg-quantum-accent selection:text-black">
      {/* Background Gradients */}
      <div className="fixed inset-0 overflow-hidden pointer-events-none">
        <div className="absolute top-[-10%] left-[-10%] w-[500px] h-[500px] bg-quantum-secondary/20 rounded-full blur-[100px]" />
        <div className="absolute bottom-[-10%] right-[-10%] w-[500px] h-[500px] bg-quantum-accent/10 rounded-full blur-[100px]" />
      </div>

      <div className="relative z-10 container mx-auto px-6 py-12">
        {/* Header */}
        <header className="flex justify-between items-center mb-16">
          <div className="flex items-center gap-3">
            <div className="p-2 bg-gradient-to-br from-quantum-secondary to-quantum-accent rounded-lg shadow-lg">
              <Atom size={32} className="text-white animate-spin-slow" />
            </div>
            <h1 className="text-2xl font-bold tracking-tight">Quantum<span className="text-quantum-accent">Mind</span></h1>
          </div>
          <button
            onClick={downloadSample}
            className="text-sm text-gray-400 hover:text-white flex items-center gap-2 transition-colors"
          >
            <Download size={16} /> Download Sample CSV
          </button>
        </header>

        {/* Hero Section */}
        <main className="flex flex-col items-center">
          <div className="text-center max-w-3xl mb-12">
            <h1 className="text-5xl md:text-6xl font-bold mb-6 leading-tight bg-clip-text text-transparent bg-gradient-to-b from-white to-gray-400">
              Student Feedback Analysis via <span className="text-quantum-accent">Quantum NLP</span>
            </h1>
            <p className="text-xl text-gray-400 mb-8">
              Leveraging Variational Quantum Circuits (VQC) to decode student sentiment with next-gen accuracy.
              Project for Final Year Engineering.
            </p>
          </div>

          <FileUpload onAnalysisComplete={setResults} />

          {results && (
            <ResultsDashboard data={results} />
          )}

          {!results && (
            <div className="mt-20 grid grid-cols-1 md:grid-cols-3 gap-8 text-center opacity-50 max-w-4xl">
              <div className="p-4">
                <h3 className="text-quantum-accent font-bold mb-2">Preprocessing</h3>
                <p className="text-sm">TF-IDF Vectorization & Dimensionality Reduction</p>
              </div>
              <div className="p-4 border-x border-quantum-700">
                <h3 className="text-quantum-accent font-bold mb-2">Quantum Encoding</h3>
                <p className="text-sm">Angle Embedding into 4-Qubit State</p>
              </div>
              <div className="p-4">
                <h3 className="text-quantum-accent font-bold mb-2">Classification</h3>
                <p className="text-sm">Strongly Entangling Layers & PauliZ Measurement</p>
              </div>
            </div>
          )}
        </main>

        <footer className="mt-24 text-center text-gray-600 text-sm pb-8">
          <p>&copy; {new Date().getFullYear()} Major Project. Built with React + FastAPI + PennyLane.</p>
        </footer>
      </div>
    </div>
  );
}

export default App;
