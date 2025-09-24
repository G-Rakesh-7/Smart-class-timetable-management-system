import React, { useState } from "react";
import { generateTimetable } from "../services/api";

function TimetablePage() {
  const [timetable, setTimetable] = useState(null);

  const handleGenerate = async () => {
    const res = await generateTimetable();
    setTimetable(res.data);
  };

  return (
    <div className="min-h-screen bg-gray-100 p-6">
      <h1 className="text-4xl font-bold text-center text-blue-600 mb-8">Timetable Generator</h1>

      <div className="flex justify-center mb-8">
        <button className="bg-blue-500 text-white px-6 py-3 rounded-lg shadow hover:bg-blue-600 transition" onClick={handleGenerate}>
          Generate Timetable
        </button>
      </div>

      {timetable && (
        <div className="overflow-x-auto">
          <table className="min-w-full bg-white shadow rounded-lg">
            <thead>
              <tr className="bg-blue-100 text-gray-700">
                <th className="p-3 border">Day / Time</th>
                {Object.keys(timetable["Monday"]).map(slot => (
                  <th key={slot} className="p-3 border">{slot}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {Object.entries(timetable).map(([day, slots]) => (
                <tr key={day} className="hover:bg-gray-50">
                  <td className="p-2 border font-semibold">{day}</td>
                  {Object.values(slots).map((val, i) => (
                    <td key={i} className="p-2 border">{val}</td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}

export default TimetablePage;
