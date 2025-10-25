// App.jsx
import React, { useState } from "react";
import GenerateQuizTab from "./tabs/GenerateQuizTab";
import HistoryTab from "./tabs/HistoryTab";
import "./index.css";


export default function App() {
  const [active, setActive] = useState("generate");
  return (
    <div className="min-h-screen bg-gray-50 p-6">
      <div className="max-w-4xl mx-auto">
        <header className="mb-6">
          <h1 className="text-3xl font-bold">AI Wikipedia Quiz Generator</h1>
          <p className="text-sm text-gray-600">
            Enter a Wikipedia URL to generate a short quiz (5-10 Qs) using an
            LLM.
          </p>
        </header>

        <nav className="mb-4">
          <button
            onClick={() => setActive("generate")}
            className={`px-3 py-1 mr-2 ${
              active === "generate"
                ? "bg-blue-600 text-white"
                : "bg-white border"
            }`}
          >
            Generate Quiz
          </button>
          <button
            onClick={() => setActive("history")}
            className={`${
              active === "history"
                ? "bg-blue-600 text-white"
                : "bg-white border"
            } px-3 py-1`}
          >
            History
          </button>
        </nav>

        <main>
          {active === "generate" ? <GenerateQuizTab /> : <HistoryTab />}
        </main>
      </div>
    </div>
  );
}
