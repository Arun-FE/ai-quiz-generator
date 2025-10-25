// HistoryTable.jsx
import React from "react";

export default function HistoryTable({ items, onDetails }) {
  if (!items || items.length === 0) return <div>No history yet.</div>;
  return (
    <table className="min-w-full table-auto border">
      <thead>
        <tr className="bg-gray-100">
          <th className="px-4 py-2">ID</th>
          <th className="px-4 py-2">Title</th>
          <th className="px-4 py-2">URL</th>
          <th className="px-4 py-2">Date</th>
          <th className="px-4 py-2">Action</th>
        </tr>
      </thead>
      <tbody>
        {items.map((r) => (
          <tr key={r.id} className="border-t">
            <td className="px-4 py-2">{r.id}</td>
            <td className="px-4 py-2">{r.title}</td>
            <td className="px-4 py-2 break-all">{r.url}</td>
            <td className="px-4 py-2">
              {new Date(r.date_generated).toLocaleString()}
            </td>
            <td className="px-4 py-2">
              <button
                className="px-3 py-1 bg-blue-500 text-white rounded"
                onClick={() => onDetails(r.id)}
              >
                Details
              </button>
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
