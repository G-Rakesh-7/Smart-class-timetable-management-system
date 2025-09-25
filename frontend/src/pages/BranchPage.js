import React from "react";
import { useParams, useNavigate } from "react-router-dom";

// Branch options for each program
const BRANCHES = {
  UG: [
    { name: "CSE", fullName: "Computer Science and Engineering" },
    { name: "ECE", fullName: "Electronics and Communication Engineering" }
  ],
  PG: [
    { name: "CS", fullName: "Computer Science" },
    { name: "IT", fullName: "Information Technology" }
  ]
};

function BranchPage() {
  const { program } = useParams();
  const navigate = useNavigate();

  const handleSelect = (branch) => {
    navigate(`/semester/${program}`, { state: { program, branch: branch.name } });
  };

  const branches = BRANCHES[program] || [];

  return (
    <div className="center-screen">
      <div className="neon-card" style={{maxWidth: 720, width: '100%'}}>
        <h2 className="neon-title">{program} - Select Branch</h2>
        <div style={{
          display: 'grid',
          gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))',
          gap: 16
        }}>
          {branches.map(branch => (
            <button 
              key={branch.name} 
              className="neon-btn primary" 
              onClick={() => handleSelect(branch)}
              style={{padding: '16px'}}
            >
              <div style={{fontSize: '18px', fontWeight: 'bold'}}>{branch.name}</div>
              <div style={{fontSize: '12px', opacity: 0.8, marginTop: '4px'}}>{branch.fullName}</div>
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}

export default BranchPage;
