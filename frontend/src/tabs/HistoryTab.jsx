// HistoryTab.jsx
import React, { useEffect, useState } from "react";
import { fetchHistory, fetchQuizById } from "../services/api";
import HistoryTable from "../components/HistoryTable";
import QuizDisplay from "../components/QuizDisplay";

export default function HistoryTab() {
  const [items, setItems] = useState([]);
  const [selectedQuiz, setSelectedQuiz] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  async function loadHistory() {
    setLoading(true);
    setError(null);
    try {
      const data = await fetchHistory();
      setItems(data);
    } catch (e) {
      setError("Could not load history");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadHistory();
  }, []);

  async function handleDetails(id) {
    setLoading(true);
    try {
      const data = await fetchQuizById(id);
      setSelectedQuiz(data.quiz);
    } catch (e) {
      setError("Could not fetch quiz details");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div>
      <div className="mb-4">
        <button
          onClick={loadHistory}
          className="px-3 py-1 bg-blue-500 text-white rounded"
        >
          Refresh
        </button>
      </div>
      {loading && <div>Loading...</div>}
      {error && <div className="text-red-600">{error}</div>}
      <HistoryTable items={items} onDetails={handleDetails} />
      {selectedQuiz && (
        <div className="mt-4">
          <h3 className="text-xl font-semibold mb-2">Quiz Details</h3>
          <QuizDisplay quiz={selectedQuiz} />
        </div>
      )}
    </div>
  );
}
