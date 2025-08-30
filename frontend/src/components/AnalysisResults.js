import React from 'react';
import './AnalysisResults.css';

const AnalysisResults = ({ results }) => {
  if (!results) {
    return <div className="analysis-results" role="status">No analysis results available.</div>;
  }

  // Extract the actual analysis data from the API response
  const analysisData = results.data && results.data.data ? results.data.data : null;

  return (
    <div className="analysis-results">
      <h2>Analysis Results</h2>
      <div className="results-content">
        <h3>Document Information</h3>
        <p><strong>Document ID:</strong> {results.document_id}</p>
        <p><strong>Status:</strong> {results.status}</p>
        
        {analysisData && (
          <>
            {analysisData.image_path && (
              <div className="image-container">
                <h3>Original Image</h3>
                <img
                  src={`http://localhost:8000/api/documents/image/${results.document_id}`}
                  alt="Medical scan"
                  className="medical-image"
                />
              </div>
            )}
            
            <h3>Medical Analysis</h3>
            <div className="medical-analysis">
              {analysisData.findings && analysisData.findings.length > 0 && (
                <>
                  <h4>Findings</h4>
                  <ul className="findings-list">
                    {analysisData.findings.map((finding, index) => (
                      <li key={index} className="finding-item">
                        <span className="finding-label">{finding.label}</span>
                        <span className="finding-confidence">
                          Confidence: {(finding.confidence * 100).toFixed(2)}%
                        </span>
                      </li>
                    ))}
                  </ul>
                </>
              )}
              
              {analysisData.recommendations && analysisData.recommendations.length > 0 && (
                <>
                  <h4>Recommendations</h4>
                  <ul className="recommendations-list">
                    {analysisData.recommendations.map((recommendation, index) => (
                      <li key={index} className="recommendation-item">
                        {recommendation}
                      </li>
                    ))}
                  </ul>
                </>
              )}
              
              {analysisData.confidence && (
                <p><strong>Overall Confidence Score:</strong> {(analysisData.confidence * 100).toFixed(2)}%</p>
              )}
            </div>
          </>
        )}
      </div>
    </div>
  );
};

export default AnalysisResults;