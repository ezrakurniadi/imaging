import React, { createContext, useState, useContext } from 'react';

// Create the context
const AppContext = createContext();

// Create a provider component
export const AppProvider = ({ children }) => {
  const [documents, setDocuments] = useState([]);
  const [analysisResults, setAnalysisResults] = useState(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);

  // Function to add a document
  const addDocument = (document) => {
    setDocuments([...documents, document]);
  };

  // Function to remove a document
  const removeDocument = (documentId) => {
    setDocuments(documents.filter(doc => doc.id !== documentId));
  };

  // Function to set analysis results
  const setAnalysisResult = (results) => {
    setAnalysisResults(results);
  };

  // Function to clear analysis results
  const clearAnalysisResults = () => {
    setAnalysisResults(null);
  };

  // Function to set analyzing state
  const setAnalyzing = (analyzing) => {
    setIsAnalyzing(analyzing);
  };

  // Value object to be provided to consumers
  const value = {
    documents,
    analysisResults,
    isAnalyzing,
    addDocument,
    removeDocument,
    setAnalysisResult,
    clearAnalysisResults,
    setAnalyzing
  };

  return (
    <AppContext.Provider value={value}>
      {children}
    </AppContext.Provider>
  );
};

// Custom hook to use the context
export const useAppContext = () => {
  const context = useContext(AppContext);
  if (context === undefined) {
    throw new Error('useAppContext must be used within an AppProvider');
  }
  return context;
};

export default AppContext;