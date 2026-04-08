import React, { useState } from 'react';
import axios from 'axios';
import { Upload, FileText, Loader2 } from 'lucide-react';
import { motion } from 'framer-motion';

const FileUpload = ({ onAnalysisComplete }) => {
    const [file, setFile] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const handleDragOver = (e) => {
        e.preventDefault();
    };

    const handleDrop = (e) => {
        e.preventDefault();
        if (e.dataTransfer.files && e.dataTransfer.files[0]) {
            setFile(e.dataTransfer.files[0]);
        }
    };

    const handleFileChange = (e) => {
        if (e.target.files && e.target.files[0]) {
            setFile(e.target.files[0]);
        }
    };

    const handleUpload = async () => {
        if (!file) return;

        setLoading(true);
        setError(null);
        const formData = new FormData();
        formData.append('file', file);

        try {
            // In production, use env var for URL
            const response = await axios.post('http://127.0.0.1:8000/analyze', formData, {
                headers: {
                    'Content-Type': 'multipart/form-data',
                },
            });
            onAnalysisComplete(response.data);
        } catch (err) {
            console.error(err);
            setError("Failed to process file. Ensure backend is running.");
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="w-full max-w-2xl mx-auto p-6 bg-quantum-800 rounded-xl border border-quantum-700 shadow-2xl backdrop-blur-lg bg-opacity-50">
            <div
                className="border-2 border-dashed border-quantum-accent/30 rounded-lg p-12 text-center transition-all hover:border-quantum-accent/80 hover:bg-quantum-700/50"
                onDragOver={handleDragOver}
                onDrop={handleDrop}
            >
                <input
                    type="file"
                    accept=".csv"
                    onChange={handleFileChange}
                    className="hidden"
                    id="file-upload"
                />

                {!file ? (
                    <label htmlFor="file-upload" className="cursor-pointer flex flex-col items-center gap-4">
                        <div className="p-4 bg-quantum-700 rounded-full text-quantum-accent shadow-[0_0_15px_rgba(0,242,255,0.3)]">
                            <Upload size={32} />
                        </div>
                        <div>
                            <p className="text-xl font-semibold text-white">Drop your CSV file here</p>
                            <p className="text-gray-400 mt-2">or click to browse</p>
                        </div>
                        <p className="text-xs text-gray-500 mt-4">Supported columns: Feedback, Review, Comments</p>
                    </label>
                ) : (
                    <div className="flex flex-col items-center gap-4">
                        <FileText size={48} className="text-quantum-secondary" />
                        <p className="text-lg font-medium">{file.name}</p>
                        <button
                            onClick={() => setFile(null)}
                            className="text-sm text-red-400 hover:text-red-300 underline"
                        >
                            Remove
                        </button>

                        <button
                            onClick={handleUpload}
                            disabled={loading}
                            className="mt-4 px-8 py-3 bg-gradient-to-r from-quantum-secondary to-quantum-accent text-white font-bold rounded-lg shadow-lg hover:shadow-[0_0_20px_rgba(123,47,247,0.5)] transition-all flex items-center gap-2"
                        >
                            {loading ? (
                                <>
                                    <Loader2 className="animate-spin" /> Processing Quantum Circuit...
                                </>
                            ) : (
                                "Run QNLP Analysis"
                            )}
                        </button>
                    </div>
                )}
            </div>

            {loading && (
                <div className="mt-6">
                    <p className="text-center text-quantum-accent mb-2 text-sm animate-pulse">Encoding Classical Data to Quantum States...</p>
                    <div className="h-2 bg-quantum-900 rounded-full overflow-hidden">
                        <motion.div
                            className="h-full bg-quantum-accent"
                            initial={{ width: "0%" }}
                            animate={{ width: "100%" }}
                            transition={{ duration: 2, repeat: Infinity }}
                        />
                    </div>
                </div>
            )}

            {error && (
                <div className="mt-4 p-4 bg-red-900/20 border border-red-500/50 text-red-200 rounded text-center">
                    {error}
                </div>
            )}
        </div>
    );
};

export default FileUpload;
