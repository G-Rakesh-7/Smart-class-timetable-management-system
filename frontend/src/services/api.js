import axios from "axios";

// Base URL of your Flask backend
const API = axios.create({
  baseURL: "http://127.0.0.1:5000/api",  // Make sure Flask backend is running here
});

// -------- Auth --------
export const login = (username, password) =>
  API.post("/auth/login", { username, password });

// -------- Faculty APIs --------
export const getFaculties = async () => API.get("/faculties");
export const addFaculty = async (faculty) => API.post("/faculties", faculty);

// -------- Subject APIs --------
export const getSubjects = async () => API.get("/subjects");
export const addSubject = async (subject) => API.post("/subjects", subject);

// -------- Room APIs --------
export const getRooms = async () => API.get("/rooms");
export const addRoom = async (room) => API.post("/rooms", room);

// -------- Timetable APIs --------
export const generateTimetable = async () => API.get("/timetable/generate");
export const getTimetable = async () => API.get("/timetable");
