// QuizDisplay.jsx
import React from "react";

export default function QuizDisplay({ quiz }) {
  if (!quiz) return null;
  const { title, summary, questions, key_entities, topics } = quiz;
  return (
    <div className="p-4 bg-white rounded shadow">
      <h2 className="text-2xl font-semibold mb-2">{title}</h2>
      <p className="mb-4">{summary}</p>

      <div className="mb-4">
        <h3 className="font-medium">Questions</h3>
        <ol className="list-decimal pl-6">
          {questions.map((q, idx) => (
            <li key={idx} className="mb-3">
              <div className="font-semibold">{q.question}</div>
              <ul className="list-disc pl-6">
                {q.choices.map((c, ci) => (
                  <li
                    key={ci}
                    className={ci === q.correct_choice_index ? "font-bold" : ""}
                  >
                    {c}
                  </li>
                ))}
              </ul>
              {q.explanation && (
                <div className="mt-1 text-sm text-gray-600">
                  Explanation: {q.explanation}
                </div>
              )}
            </li>
          ))}
        </ol>
      </div>

      {key_entities && key_entities.length > 0 && (
        <div className="mt-2">
          <strong>Key Entities:</strong> {key_entities.join(", ")}
        </div>
      )}
      {topics && topics.length > 0 && (
        <div className="mt-1">
          <strong>Topics:</strong> {topics.join(", ")}
        </div>
      )}
    </div>
  );
}
