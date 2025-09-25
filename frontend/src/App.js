import React from "react";
import { Routes, Route } from "react-router-dom";
import Login from "./components/Login";
import Signup from "./components/Signup";
import Dashboard from "./pages/Dashboard";
import TimetablePage from "./pages/TimetablePage";
import ProfilePage from "./pages/ProfilePage";
import CourseRegistration from "./pages/CourseRegistration";
import BranchPage from "./pages/BranchPage";
import SemesterPage from "./pages/SemesterPage";
import AchievementsPage from "./pages/AchievementsPage";

function App() {
  return (
    <Routes>
      <Route path="/" element={<Login />} />
      <Route path="/signup" element={<Signup />} />
      <Route path="/dashboard" element={<Dashboard />} />
      <Route path="/timetable" element={<TimetablePage />} />
      <Route path="/profile" element={<ProfilePage />} />
      <Route path="/register" element={<CourseRegistration />} />
      <Route path="/branch/:program" element={<BranchPage />} />
      <Route path="/semester/:program" element={<SemesterPage />} />
      <Route path="/achievements" element={<AchievementsPage />} />
    </Routes>
  );
}

export default App;
