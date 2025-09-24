import React from "react";
import { useNavigate } from "react-router-dom";

function CourseRegistration() {
  const navigate = useNavigate();

  return (
    <div className="center-screen">
      <div className="neon-card" style={{maxWidth: 520, width: '100%'}}>
        <h2 className="neon-title">Course Registration</h2>
        <p className="neon-subtitle" style={{marginBottom: 16}}>Choose your program</p>
        <div style={{display: 'flex', gap: 12}}>
          <button className="neon-btn primary" onClick={() => navigate('/semester/UG')}>Undergraduate (UG)</button>
          <button className="neon-btn secondary" onClick={() => navigate('/semester/PG')}>Postgraduate (PG)</button>
        </div>
      </div>
    </div>
  );
}

export default CourseRegistration;


