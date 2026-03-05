import React, { useState, useEffect } from 'react';

const RefinementLog = () => {
  const [history, setHistory] = useState([]);
  
  useEffect(() => {
    // Fetch graph history from API
    fetch('/api/graph/123/history')
      .then(response => response.json())
      .then(data => setHistory(data.history));
  }, []);
  
  return (
    <div>
      <h2>Graph Refinement Log</h2>
      
      {history.length === 0 ? (
        <p>No refinement history available.</p>
      ) : (
        <table>
          <thead>
            <tr>
              <th>Version</th>
              <th>Type</th>
              <th>Timestamp</th>
              <th>Description</th>
            </tr>
          </thead>
          <tbody>
            {history.map((entry, index) => (
              <tr key={index}>
                <td>{entry.version}</td>
                <td>{entry.type}</td>
                <td>{entry.timestamp}</td>
                <td>{entry.description}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
};

export default RefinementLog;
