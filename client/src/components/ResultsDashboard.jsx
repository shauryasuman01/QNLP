import React from 'react';
import { motion } from 'framer-motion';
import { CheckCircle, XCircle, MinusCircle, Zap } from 'lucide-react';

const ResultsDashboard = ({ data }) => {
    if (!data || !data.data) return null;

    const results = data.data;
    const total = results.length;
    const positive = results.filter(r => r.sentiment === 'Positive').length;
    const negative = results.filter(r => r.sentiment === 'Negative').length;

    const StatCard = ({ title, count, color, Icon }) => (
        <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className={`p-6 rounded-xl border border-${color}-500/30 bg-gradient-to-br from-quantum-800 to-quantum-900 shadow-xl`}
        >
            <div className="flex justify-between items-start">
                <div>
                    <p className="text-gray-400 text-sm">{title}</p>
                    <h3 className="text-3xl font-bold mt-1">{count}</h3>
                </div>
                <Icon className={`text-${color}-400`} size={24} />
            </div>
            <div className="mt-4 h-1 w-full bg-quantum-900 rounded-full">
                <div
                    className={`h-full bg-${color}-400 rounded-full`}
                    style={{ width: `${(count / total) * 100}%` }}
                />
            </div>
        </motion.div>
    );

    return (
        <div className="w-full max-w-6xl mx-auto mt-12 mb-20">
            <h2 className="text-2xl font-bold mb-6 flex items-center gap-2">
                <Zap className="text-quantum-accent" /> Analysis Results
            </h2>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
                <StatCard title="Total Feedback" count={total} color="gray" Icon={MinusCircle} />
                <StatCard title="Positive Sentiment" count={positive} color="green" Icon={CheckCircle} />
                <StatCard title="Negative Sentiment" count={negative} color="red" Icon={XCircle} />
            </div>

            <div className="bg-quantum-800 rounded-xl border border-quantum-700 overflow-hidden">
                <div className="p-4 bg-quantum-900/50 border-b border-quantum-700 font-semibold grid grid-cols-12 gap-4 text-sm text-gray-400">
                    <div className="col-span-1">#</div>
                    <div className="col-span-7">Feedback Content</div>
                    <div className="col-span-2">Sentiment</div>
                    <div className="col-span-2 text-right">Q-Score</div>
                </div>

                <div className="divide-y divide-quantum-700 max-h-[600px] overflow-y-auto">
                    {results.map((item, idx) => (
                        <motion.div
                            key={idx}
                            initial={{ opacity: 0 }}
                            animate={{ opacity: 1 }}
                            transition={{ delay: idx * 0.05 }}
                            className="p-4 grid grid-cols-12 gap-4 hover:bg-quantum-700/30 transition-colors items-center text-sm"
                        >
                            <div className="col-span-1 text-gray-500">{idx + 1}</div>
                            <div className="col-span-7 font-medium text-gray-200">{item.text}</div>
                            <div className="col-span-2">
                                <span className={`px-2 py-1 rounded text-xs border ${item.sentiment === 'Positive'
                                        ? 'bg-green-500/20 text-green-300 border-green-500/30'
                                        : 'bg-red-500/20 text-red-300 border-red-500/30'
                                    }`}>
                                    {item.sentiment}
                                </span>
                            </div>
                            <div className="col-span-2 text-right font-mono text-quantum-accent">
                                {item.score?.toFixed(4) || "0.0000"}
                            </div>
                        </motion.div>
                    ))}
                </div>
            </div>
        </div>
    );
};

export default ResultsDashboard;
