// GenerateQuizTab.jsx
import React, { useState } from "react";
import { generateQuiz } from "../services/api";
import QuizDisplay from "../components/QuizDisplay";

export default function GenerateQuizTab() {
  const [url, setUrl] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  async function handleSubmit(e) {
    e.preventDefault();
    setError(null);
    setResult(null);
    if (!url) return setError("Please enter a URL.");
    setLoading(true);
    try {
      const res = await generateQuiz(url);
      setResult(res.quiz);
    } catch (err) {
      setError(err.message || "Failed to generate quiz");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div>
      <form onSubmit={handleSubmit} className="mb-4">
        <input
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          placeholder="Enter Wikipedia URL"
          className="border p-2 w-3/4"
        />
        <button className="ml-2 p-2 bg-green-600 text-white rounded">
          Generate
        </button>
      </form>
      {loading && <div>Generating quiz — please wait...</div>}
      {error && <div className="text-red-600">{error}</div>}
      {result && <QuizDisplay quiz={result} />}
    </div>
  );
}
