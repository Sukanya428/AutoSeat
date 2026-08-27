import { useState } from "react";
import "./App.css";

function App() {
  const [userType, setUserType] = useState(null);

  if (userType === "student") {
    return (
      <div className="app">
        <div className="card">
          <h1>AutoSeat 🚖</h1>
          <p>Are you going to college today?</p>

          <button className="going">YES, I'M GOING</button>
          <button className="not-going">NO, NOT TODAY</button>
        </div>
      </div>
    );
  }

  if (userType === "driver") {
    return (
      <div className="app">
        <div className="card">
          <h1>🚖 मेरी सवारी</h1>
          <h2>आज कौन-कौन कॉलेज जाएगा?</h2>

          <button className="ask-button">
            📢 बच्चों से पूछें
          </button>

          <div className="stats">
            <p>कुल जुड़े बच्चे: 0</p>
            <p>जवाब दिया: 0</p>
            <p>जाने वाले: 0</p>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="app">
      <div className="card">
        <h1>AutoSeat 🚖</h1>
        <p>Choose how you want to continue</p>

        <button onClick={() => setUserType("student")}>
          🎓 I'm a Student
        </button>

        <button onClick={() => setUserType("driver")}>
          🚖 मैं ड्राइवर हूँ
        </button>
      </div>
    </div>
  );
}

export default App;