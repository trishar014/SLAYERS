import React from 'react';

const ResultCard = ({ result }) => {
  if (!result) return null;

  const { status, confidence, reasons, error } = result;

  if (error) {
    return (
      <div className="error-message">
        <strong>Error: </strong> {error}
      </div>
    );
  }

  // Determine status class based on the result status string
  const statusClass = status ? status.toLowerCase() : 'safe';
  
  // Format confidence as percentage
  const confidencePercent = confidence ? Math.round(confidence * 100) : 0;

  return (
    <div className="result-card">
      <div className="status-header">
        <div className={`status-badge ${statusClass}`}>
          {status || 'Unknown'}
        </div>
        <div className="confidence-score">
          <span>Confidence Score</span>
          <strong>{confidencePercent}%</strong>
        </div>
      </div>
      
      {reasons && reasons.length > 0 && (
        <div className="reasons-section">
          <h3>Detection Reasons</h3>
          <ul className="reasons-list">
            {reasons.map((reason, index) => (
              <li key={index}>{reason}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};

export default ResultCard;
