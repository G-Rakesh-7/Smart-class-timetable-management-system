import React from "react";

function Controls({ onGenerate, onClear }) {
  return (
    <div style={{ margin: "20px 0" }}>
      {onGenerate && (
        <button
          onClick={onGenerate}
          style={{
            padding: "8px 15px",
            marginRight: "10px",
            backgroundColor: "#4CAF50",
            color: "white",
            border: "none",
            borderRadius: "4px",
            cursor: "pointer",
          }}
        >
          Generate Timetable
        </button>
      )}
      {onClear && (
        <button
          onClick={onClear}
          style={{
            padding: "8px 15px",
            backgroundColor: "#f44336",
            color: "white",
            border: "none",
            borderRadius: "4px",
            cursor: "pointer",
          }}
        >
          Clear
        </button>
      )}
    </div>
  );
}

export default Controls;
