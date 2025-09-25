import React, { useState, useEffect } from "react";

function ProfilePage() {
  const [profile, setProfile] = useState(null);

  useEffect(() => {
    // Get user data from localStorage
    const userData = localStorage.getItem('user');
    if (userData) {
      const user = JSON.parse(userData);
      setProfile({
        name: user.name,
        registrationNumber: user.registration_no,
        email: user.email,
        phone: user.phone,
        program: user.program === 'UG' ? 'Undergraduate (UG)' : 'Postgraduate (PG)',
        year: user.program === 'UG' ? 'B.Tech' : 'M.Tech',
      });
    }
  }, []);

  if (!profile) {
    return (
      <div className="center-screen">
        <div className="neon-card" style={{maxWidth: 680, width: '100%'}}>
          <h2 className="neon-title">Profile</h2>
          <p style={{color: 'var(--neon-pink)', textAlign: 'center'}}>
            Please login to view your profile
          </p>
        </div>
      </div>
    );
  }

  return (
    <div className="center-screen">
      <div className="neon-card" style={{maxWidth: 680, width: '100%'}}>
        <h2 className="neon-title">Profile</h2>
        <div style={{display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 16}}>
          <div>
            <div className="neon-subtitle">Name</div>
            <div>{profile.name}</div>
          </div>
          <div>
            <div className="neon-subtitle">Registration No.</div>
            <div>{profile.registrationNumber}</div>
          </div>
          <div>
            <div className="neon-subtitle">Email</div>
            <div>{profile.email}</div>
          </div>
          <div>
            <div className="neon-subtitle">Phone</div>
            <div>{profile.phone}</div>
          </div>
          <div>
            <div className="neon-subtitle">Program</div>
            <div>{profile.program}</div>
          </div>
          <div>
            <div className="neon-subtitle">Degree</div>
            <div>{profile.year}</div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default ProfilePage;


