import React, { useState, useEffect } from "react";
import { useLocation } from "react-router-dom";
import { generateTimetable, getCourseOfferings } from "../services/api";

function TimetablePage() {
  const [timetable, setTimetable] = useState(null);
  const [offerings, setOfferings] = useState([]);
  const [loading, setLoading] = useState(false);
  const location = useLocation();
  const selection = location.state || {};

  useEffect(() => {
    if (selection.program && selection.semester) {
      loadCourseOfferings();
    }
  }, [selection.program, selection.semester]);

  const loadCourseOfferings = async () => {
    try {
      const res = await getCourseOfferings(selection.program, selection.semester);
      setOfferings(res.data);
    } catch (error) {
      console.error("Failed to load course offerings:", error);
    }
  };

  const handleGenerate = async () => {
    setLoading(true);
    try {
      const res = await generateTimetable(selection.program, selection.semester);
      setTimetable(res.data);
    } catch (error) {
      alert("Failed to generate timetable: " + (error.response?.data?.error || error.message));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="center-screen" style={{flexDirection: 'column', width: '100%'}}>
      <h1 className="neon-title" style={{marginBottom: 8}}>Timetable Generator</h1>
      {selection.program && selection.semester && (
        <p className="neon-subtitle" style={{marginBottom: 16}}>
          {selection.program} - {selection.semester}
        </p>
      )}

      {offerings.length > 0 && (
        <div style={{marginBottom: 16, maxWidth: 800, width: '100%'}}>
          <h3 style={{color: 'var(--neon-blue)', marginBottom: 12}}>Available Courses:</h3>
          <div style={{display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))', gap: 12}}>
            {offerings.map(offering => (
              <div key={offering.id} className="neon-card" style={{padding: 12}}>
                <div style={{fontWeight: 'bold', color: 'var(--neon-green)'}}>{offering.course_name}</div>
                <div style={{fontSize: '0.9em', opacity: 0.8}}>Code: {offering.course_code}</div>
                <div style={{fontSize: '0.9em', opacity: 0.8}}>Faculty: {offering.faculty_name}</div>
                <div style={{fontSize: '0.9em', opacity: 0.8}}>
                  Enrolled: {offering.enrolled_count}/{offering.max_students}
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      <div style={{maxWidth: 300, width: '100%', marginBottom: 16}}>
        <button 
          className="neon-btn primary" 
          onClick={handleGenerate}
          disabled={loading}
        >
          {loading ? "Generating..." : "Generate Timetable"}
        </button>
      </div>

      {timetable && !timetable.error && (
        <div style={{width: '100%', maxWidth: 1000}}>
          <table className="neon-table">
            <thead>
              <tr>
                <th>Day / Time</th>
                {timetable["Monday"] && Object.keys(timetable["Monday"]).map(slot => (
                  <th key={slot}>{slot}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {Object.entries(timetable).map(([day, slots]) => (
                <tr key={day}>
                  <td style={{fontWeight: 700}}>{day}</td>
                  {slots && Object.values(slots).map((val, i) => (
                    <td key={i}>{val || ""}</td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
      
      {timetable && timetable.error && (
        <div className="neon-card" style={{maxWidth: 600, marginTop: 16}}>
          <h3 style={{color: 'var(--neon-pink)'}}>Error</h3>
          <p>{timetable.error}</p>
        </div>
      )}
    </div>
  );
}

export default TimetablePage;
