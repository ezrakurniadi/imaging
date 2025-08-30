import React, { useState, useEffect } from 'react';
import { useAppContext } from '../context/AppContext';
import './DocumentList.css';

const DocumentList = ({ documents, onAnalyze }) => {
  const { removeDocument, setAnalyzing, isAnalyzing } = useAppContext();
  const [documentList, setDocumentList] = useState(documents || []);

  useEffect(() => {
    setDocumentList(documents || []);
  }, [documents]);

  const handleAnalyze = async (documentId) => {
    try {
      setAnalyzing(true);
      const response = await fetch(`http://localhost:8000/api/analysis/process/${documentId}`, {
        method: 'POST',
      });

      if (response.ok) {
        const result = await response.json();
        onAnalyze(result);
      } else {
        alert('Analysis failed');
      }
    } catch (error) {
      console.error('Analysis error:', error);
      alert('Analysis failed');
    } finally {
      setAnalyzing(false);
    }
  };

  const handleDownload = async (documentId) => {
    try {
      const response = await fetch(`http://localhost:8000/api/documents/download/${documentId}`);
      
      if (response.ok) {
        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = documentId;
        document.body.appendChild(a);
        a.click();
        window.URL.revokeObjectURL(url);
        document.body.removeChild(a);
      } else {
        alert('Download failed');
      }
    } catch (error) {
      console.error('Download error:', error);
      alert('Download failed');
    }
  };

  const handleDelete = async (documentId) => {
    try {
      const response = await fetch(`http://localhost:8000/api/documents/delete/${documentId}`, {
        method: 'DELETE',
      });

      if (response.ok) {
        // Remove document from context
        removeDocument(documentId);
      } else {
        alert('Delete failed');
      }
    } catch (error) {
      console.error('Delete error:', error);
      alert('Delete failed');
    }
  };

  return (
    <div className="document-list">
      <h2>Uploaded Documents</h2>
      {isAnalyzing && (
        <div className="progress-bar">
          <div className="progress-bar-fill"></div>
        </div>
      )}
      {documentList.length === 0 ? (
        <p>No documents uploaded yet.</p>
      ) : (
        <ul role="list">
          {documentList.map((doc) => (
            <li key={doc.id} className="document-item">
              <span className="document-name">{doc.name}</span>
              <div className="document-actions">
                <button
                  onClick={() => handleAnalyze(doc.id)}
                  aria-label={`Analyze ${doc.name}`}
                  disabled={isAnalyzing}
                >
                  {isAnalyzing ? 'Analyzing...' : 'Analyze'}
                </button>
                <button onClick={() => handleDownload(doc.id)} aria-label={`Download ${doc.name}`}>Download</button>
                <button onClick={() => handleDelete(doc.id)} aria-label={`Delete ${doc.name}`}>Delete</button>
              </div>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
};

export default DocumentList;