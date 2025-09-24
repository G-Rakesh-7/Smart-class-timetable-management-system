import React from "react";
import { useParams, useNavigate } from "react-router-dom";

const SEMESTERS = ["Semester 1", "Semester 2", "Semester 3", "Semester 4", "Semester 5", "Semester 6", "Semester 7", "Semester 8"];

function SemesterPage() {
  const { program } = useParams();
  const navigate = useNavigate();

  const handleSelect = (semester) => {
    // Extract just the number from "Semester X"
    const semesterNumber = semester.replace('Semester ', '');
    navigate('/timetable', { state: { program, semester: semesterNumber } });
  };

  return (
    <div className="center-screen">
      <div className="neon-card" style={{maxWidth: 720, width: '100%'}}>
        <h2 className="neon-title">{program} - Select Semester</h2>
        <div style={{
          display: 'grid',
          gridTemplateColumns: 'repeat(auto-fit, minmax(160px, 1fr))',
          gap: 12
        }}>
          {SEMESTERS.map(s => (
            <button key={s} className="neon-btn primary" onClick={() => handleSelect(s)}>{s}</button>
          ))}
        </div>
      </div>
    </div>
  );
}

export default SemesterPage;


