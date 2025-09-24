import React from "react";

function TimetableView({ timetable }) {
  if (!timetable) return <p>No timetable generated yet.</p>;

  return (
    <table border="1">
      <thead>
        <tr>
          <th>Time Slot</th>
          {Object.keys(timetable).map((day) => (
            <th key={day}>{day}</th>
          ))}
        </tr>
      </thead>
      <tbody>
        {["9-10","10-11","11-12","12-1","2-3","3-4"].map((slot) => (
          <tr key={slot}>
            <td>{slot}</td>
            {Object.keys(timetable).map((day) => (
              <td key={day}>{timetable[day][slot] || ""}</td>
            ))}
          </tr>
        ))}
      </tbody>
    </table>
  );
}

export default TimetableView;
