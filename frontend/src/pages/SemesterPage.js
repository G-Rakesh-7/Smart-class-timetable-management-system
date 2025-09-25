import React from "react";
import { useParams, useNavigate, useLocation } from "react-router-dom";

function SemesterPage() {
  const { program } = useParams();
  const navigate = useNavigate();
  const location = useLocation();
  const branch = location.state?.branch;


  // Different semester counts for UG and PG
  const getSemesters = () => {
    if (program === 'UG') {
      return ["Semester 1", "Semester 2", "Semester 3", "Semester 4", "Semester 5", "Semester 6", "Semester 7", "Semester 8"];
    } else if (program === 'PG') {
      return ["Semester 1", "Semester 2", "Semester 3", "Semester 4"];
    }
    return [];
  };

  const handleSelect = (semester) => {
    // Extract just the number from "Semester X"
    const semesterNumber = semester.replace('Semester ', '');
    navigate('/timetable', { state: { program, branch, semester: semesterNumber } });
  };

  // If no branch is passed, show error message and redirect back
  if (!branch) {
    return (
      <div className="center-screen">
        <div className="neon-card" style={{maxWidth: 600, width: '100%'}}>
          <h2 className="neon-title" style={{color: 'var(--neon-pink)'}}>Error</h2>
          <p style={{color: 'var(--neon-blue)', marginBottom: '20px'}}>
            No branch selected. Redirecting back to branch selection...
          </p>
          <button 
            className="neon-btn primary" 
            onClick={() => navigate(`/branch/${program}`)}
          >
            Go Back to Branch Selection
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="center-screen">
      <div className="neon-card" style={{maxWidth: 720, width: '100%'}}>
        <h2 className="neon-title">{program} - {branch} - Select Semester</h2>
        <div style={{
          display: 'grid',
          gridTemplateColumns: 'repeat(auto-fit, minmax(160px, 1fr))',
          gap: 12
        }}>
          {getSemesters().map(s => (
            <button key={s} className="neon-btn primary" onClick={() => handleSelect(s)}>{s}</button>
          ))}
        </div>
      </div>
    </div>
  );
}

export default SemesterPage;


