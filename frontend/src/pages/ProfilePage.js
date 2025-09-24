import React from "react";

function ProfilePage() {
  // Static mock data for now; can be wired to backend later
  const profile = {
    name: "John Doe",
    registrationNumber: "22CS1001",
    email: "john.doe@example.com",
    phone: "+91 98765 43210",
    program: "UG - B.Tech CSE",
    year: "3rd Year",
  };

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
            <div className="neon-subtitle">Year</div>
            <div>{profile.year}</div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default ProfilePage;


