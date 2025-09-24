import React, { useState } from "react";
import { useNavigate } from "react-router-dom";

function Login() {
  const navigate = useNavigate();
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  const handleLogin = () => {
    if (username && password) {
      navigate("/dashboard");
    } else {
      alert("Please enter username and password");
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

        {/* Login Button */}
        <button
          onClick={handleLogin}
          className="neon-btn primary"
        >
          Login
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
