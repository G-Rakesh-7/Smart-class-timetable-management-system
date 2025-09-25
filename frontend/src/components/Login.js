import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import { login } from "../services/api";

function Login() {
  const navigate = useNavigate();
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleLogin = async () => {
    if (!username || !password) {
      setError("Please enter username and password");
      return;
    }

    setLoading(true);
    setError("");

    try {
      console.log("Attempting login with:", { username, password });
      const response = await login(username, password);
      console.log("Login response:", response);
      
      // Store user data in localStorage
      localStorage.setItem('user', JSON.stringify(response.data.user));
      localStorage.setItem('token', response.data.token);
      
      console.log("User data stored:", response.data.user);
      navigate("/dashboard");
    } catch (error) {
      console.error("Login error:", error);
      console.error("Error response:", error.response);
      setError(error.response?.data?.message || "Login failed");
    } finally {
      setLoading(false);
    }
  };

  const handleSignUp = () => {
    navigate("/signup");
  };

  return (
    <div className="center-screen">
      {/* Card */}
      <div className="neon-card">

        {/* Heading */}
        <h2 className="neon-title">Smart Classroom Scheduler</h2>

        {/* Username Input */}
        <input
          type="text"
          placeholder="Username"
          value={username}
          onChange={(e) => setUsername(e.target.value)}
          className="neon-input"
        />

        {/* Password Input */}
        <input
          type="password"
          placeholder="Password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          className="neon-input"
        />

        {/* Error Message */}
        {error && (
          <div style={{ color: 'var(--neon-pink)', marginBottom: '10px', textAlign: 'center' }}>
            {error}
          </div>
        )}

        {/* Login Button */}
        <button
          onClick={handleLogin}
          className="neon-btn primary"
          disabled={loading}
        >
          {loading ? "Logging in..." : "Login"}
        </button>

        {/* Sign Up */}
        <div className="text-center mt-4">
          <p className="neon-subtitle">Don't have an account?</p>
          <button
            onClick={handleSignUp}
            className="neon-btn secondary"
          >
            Sign Up
          </button>
        </div>
      </div>
    </div>
  );
}

export default Login;
