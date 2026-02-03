import React, { useState } from 'react';
import './styles/App.css';

function App() {
  const [activeTab, setActiveTab] = useState('dialogue');

  return (
    <div className="app">
      <header className="header">
        <h1>🌈 Ralop</h1>
        <p>De-Polarization Through Constructive Dialogue</p>
      </header>

      <nav className="nav">
        <button
          className={activeTab === 'dialogue' ? 'active' : ''}
          onClick={() => setActiveTab('dialogue')}
        >
          💬 Dialogue
        </button>
        <button
          className={activeTab === 'perspectives' ? 'active' : ''}
          onClick={() => setActiveTab('perspectives')}
        >
          👥 Perspectives
        </button>
        <button
          className={activeTab === 'values' ? 'active' : ''}
          onClick={() => setActiveTab('values')}
        >
          ❤️ Values
        </button>
      </nav>

      <main className="main">
        {activeTab === 'dialogue' && (
          <div className="tab-content">
            <h2>Meditated Dialogue</h2>
            <p>Engage in constructive conversations with AI-mediated facilitation.</p>
            <div className="placeholder">
              <p>Coming soon: AI-powered dialogue mediation</p>
            </div>
          </div>
        )}

        {activeTab === 'perspectives' && (
          <div className="tab-content">
            <h2>Explore Perspectives</h2>
            <p>Understand diverse viewpoints on important topics.</p>
            <div className="placeholder">
              <p>Coming soon: Perspective explorer</p>
            </div>
          </div>
        )}

        {activeTab === 'values' && (
          <div className="tab-content">
            <h2>Discover Shared Values</h2>
            <p>Find common ground across ideological lines.</p>
            <div className="placeholder">
              <p>Coming soon: Values assessment</p>
            </div>
          </div>
        )}
      </main>

      <footer className="footer">
        <p>Built with 🤝 to promote social harmony</p>
      </footer>
    </div>
  );
}

export default App;
