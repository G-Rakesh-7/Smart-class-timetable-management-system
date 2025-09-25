import axios from "axios";

// Base URL of your Flask backend
const API = axios.create({
  baseURL: "http://127.0.0.1:5000/api",
});

// -------- Auth --------
export const login = (username, password) => {
  console.log("API: Making login request to:", "http://127.0.0.1:5000/api/auth/login");
  console.log("API: Login data:", { username, password });
  return API.post("/auth/login", { username, password });
};

export const signup = (userData) =>
  API.post("/auth/signup", userData);

// -------- Faculty APIs --------
export const getFaculties = async () => API.get("/classroom/faculties");
export const addFaculty = async (faculty) => API.post("/classroom/add-faculty", faculty);

// -------- Subject APIs --------
export const getSubjects = async () => API.get("/classroom/subjects");
export const addSubject = async (subject) => API.post("/classroom/add-subject", subject);

// -------- Room APIs --------
export const getRooms = async () => API.get("/classroom/rooms");
export const addRoom = async (room) => API.post("/classroom/add-room", room);

// -------- Timetable APIs --------
export const generateTimetable = async (program, semester) => 
  API.post("/timetable/generate", { program, semester });

export const getCourseOfferings = async (program, semester) => 
  API.get(`/timetable/offerings/${program}/${semester}`);

export const enrollStudent = async (studentId, courseOfferingId) => 
  API.post("/timetable/enroll", { student_id: studentId, course_offering_id: courseOfferingId });

export const getTimetable = async () => API.get("/timetable");
