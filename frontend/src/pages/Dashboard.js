import React, { useState, useEffect } from "react";
import { addFaculty, addSubject, addRoom, getFaculties, getSubjects, getRooms } from "../services/api";

function Dashboard() {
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
    <div className="min-h-screen bg-gray-100 p-6">
      <h1 className="text-4xl font-bold text-center text-blue-600 mb-8">Dashboard</h1>

      {/* Action buttons */}
      <div className="flex justify-center gap-4 mb-8">
        <button className="bg-blue-500 text-white px-4 py-2 rounded-lg shadow hover:bg-blue-600" onClick={handleAddFaculty}>Add Faculty</button>
        <button className="bg-green-500 text-white px-4 py-2 rounded-lg shadow hover:bg-green-600" onClick={handleAddSubject}>Add Subject</button>
        <button className="bg-purple-500 text-white px-4 py-2 rounded-lg shadow hover:bg-purple-600" onClick={handleAddRoom}>Add Room</button>
      </div>

      {/* Info cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-white p-6 rounded-xl shadow hover:shadow-lg transition">
          <h2 className="text-xl font-semibold mb-4 text-gray-700">Faculties</h2>
          <ul className="space-y-2">
            {faculties.map(f => <li key={f.id} className="text-gray-800">{f.name} ({f.subjects.join(", ")})</li>)}
          </ul>
        </div>

        <div className="bg-white p-6 rounded-xl shadow hover:shadow-lg transition">
          <h2 className="text-xl font-semibold mb-4 text-gray-700">Subjects</h2>
          <ul className="space-y-2">
            {subjects.map(s => <li key={s.id} className="text-gray-800">{s.name} ({s.classes_per_week} classes/week)</li>)}
          </ul>
        </div>

        <div className="bg-white p-6 rounded-xl shadow hover:shadow-lg transition">
          <h2 className="text-xl font-semibold mb-4 text-gray-700">Rooms</h2>
          <ul className="space-y-2">
            {rooms.map(r => <li key={r.id} className="text-gray-800">{r.name} (Capacity: {r.capacity})</li>)}
          </ul>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
