import React from 'react';
import { useAppContext } from '../context/AppContext';
import Layout from '../components/Layout';
import DocumentUpload from '../components/DocumentUpload';
import DocumentList from '../components/DocumentList';
import AnalysisResults from '../components/AnalysisResults';
import './HomePage.css';

const HomePage = () => {
  const { documents, analysisResults, addDocument, setAnalysisResult } = useAppContext();

  const handleUpload = (uploadResult) => {
    const newDocument = {
      id: uploadResult.filename,
      name: uploadResult.filename,
    };
    addDocument(newDocument);
  };

  const handleAnalyze = (analysisResult) => {
    setAnalysisResult(analysisResult);
  };

  return (
    <Layout>
      <div className="home-page">
        <div className="content-container">
          <div className="left-column">
            <DocumentUpload onUpload={handleUpload} />
            <DocumentList documents={documents} onAnalyze={handleAnalyze} />
          </div>
          <div className="right-column">
            <AnalysisResults results={analysisResults} />
          </div>
        </div>
      </div>
    </Layout>
  );
};

export default HomePage;