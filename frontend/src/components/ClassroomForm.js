import React, { useState } from "react";
import { addFaculty, addSubject, addRoom } from "../services/api";

function ClassroomForm() {
  const [facultyName, setFacultyName] = useState("");
  const [facultySubjects, setFacultySubjects] = useState("");
  const [subjectName, setSubjectName] = useState("");
  const [classesPerWeek, setClassesPerWeek] = useState(0);
  const [roomName, setRoomName] = useState("");
  const [roomCapacity, setRoomCapacity] = useState(0);

  const handleAddFaculty = async () => {
    await addFaculty({ name: facultyName, subjects: facultySubjects.split(",") });
    alert("Faculty added!");
  };

  const handleAddSubject = async () => {
    await addSubject({ name: subjectName, classes_per_week: classesPerWeek });
    alert("Subject added!");
  };

  const handleAddRoom = async () => {
    await addRoom({ name: roomName, capacity: roomCapacity });
    alert("Room added!");
  };

  return (
    <div className="form-container">
      <h3>Add Faculty</h3>
      <input className="neon-input" placeholder="Faculty Name" value={facultyName} onChange={(e) => setFacultyName(e.target.value)} />
      <input className="neon-input" placeholder="Subjects (comma separated)" value={facultySubjects} onChange={(e) => setFacultySubjects(e.target.value)} />
      <button className="neon-btn secondary" onClick={handleAddFaculty}>Add Faculty</button>

      <h3>Add Subject</h3>
      <input className="neon-input" placeholder="Subject Name" value={subjectName} onChange={(e) => setSubjectName(e.target.value)} />
      <input className="neon-input" placeholder="Classes per week" type="number" value={classesPerWeek} onChange={(e) => setClassesPerWeek(e.target.value)} />
      <button className="neon-btn primary" onClick={handleAddSubject}>Add Subject</button>

      <h3>Add Room</h3>
      <input className="neon-input" placeholder="Room Name" value={roomName} onChange={(e) => setRoomName(e.target.value)} />
      <input className="neon-input" placeholder="Capacity" type="number" value={roomCapacity} onChange={(e) => setRoomCapacity(e.target.value)} />
      <button className="neon-btn secondary" onClick={handleAddRoom}>Add Room</button>
    </div>
  );
}

export default ClassroomForm;
