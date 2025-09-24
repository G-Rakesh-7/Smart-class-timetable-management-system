import React from "react";

function AchievementsPage() {
  // Placeholder achievements/performance cards
  const items = [
    { title: "GPA", value: "8.7/10" },
    { title: "Attendance", value: "92%" },
    { title: "Projects", value: "3 Completed" },
    { title: "Awards", value: "Hackathon Winner" },
  ];

  return (
    <div className="center-screen">
      <div style={{
        display: 'grid',
        gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))',
        gap: 16,
        width: '100%',
        maxWidth: 960
      }}>
        {items.map((it) => (
          <div key={it.title} className="neon-card">
            <div className="neon-title" style={{marginBottom: 8}}>{it.title}</div>
            <div style={{fontSize: 24}}>{it.value}</div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default AchievementsPage;


