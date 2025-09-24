import React, { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { addFaculty, addSubject, addRoom, getFaculties, getSubjects, getRooms } from "../services/api";

function Dashboard() {
  const navigate = useNavigate();
  const [faculties, setFaculties] = useState([]);
  const [subjects, setSubjects] = useState([]);
  const [rooms, setRooms] = useState([]);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    const f = await getFaculties();
    const s = await getSubjects();
    const r = await getRooms();
    setFaculties(f.data || []);
    setSubjects(s.data || []);
    setRooms(r.data || []);
  };

  const handleAddFaculty = async () => {
    const name = prompt("Enter faculty name");
    const subjectsInput = prompt("Enter subjects (comma separated)");
    await addFaculty({ name, subjects: subjectsInput.split(",") });
    fetchData();
  };

  const handleAddSubject = async () => {
    const name = prompt("Enter subject name");
    const classes = parseInt(prompt("Classes per week"), 10);
    await addSubject({ name, classes_per_week: classes });
    fetchData();
  };

  const handleAddRoom = async () => {
    const name = prompt("Enter room name");
    const capacity = parseInt(prompt("Enter capacity"), 10);
    await addRoom({ name, capacity });
    fetchData();
  };

  return (
    <div className="center-screen" style={{flexDirection: 'column', width: '100%'}}>
      <h1 className="neon-title" style={{marginBottom: 24}}>Student Dashboard</h1>

      {/* Feature tiles */}
      <div style={{
        display: 'grid',
        gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))',
        gap: 16,
        width: '100%',
        maxWidth: 1000
      }}>
        <div className="neon-card" style={{cursor: 'pointer'}} onClick={() => navigate('/profile')}>
          <h2 className="neon-title" style={{marginBottom: 8}}>Profile</h2>
          <p className="neon-subtitle">View personal details and contact info</p>
        </div>

        <div className="neon-card" style={{cursor: 'pointer'}} onClick={() => navigate('/register')}>
          <h2 className="neon-title" style={{marginBottom: 8}}>Course Registration</h2>
          <p className="neon-subtitle">Choose UG/PG and select semester</p>
        </div>

        <div className="neon-card" style={{cursor: 'pointer'}} onClick={() => navigate('/timetable')}>
          <h2 className="neon-title" style={{marginBottom: 8}}>Timetable</h2>
          <p className="neon-subtitle">Generate timetable based on selections</p>
        </div>

        <div className="neon-card" style={{cursor: 'pointer'}} onClick={() => navigate('/achievements')}>
          <h2 className="neon-title" style={{marginBottom: 8}}>Achievements</h2>
          <p className="neon-subtitle">Track performance and achievements</p>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
