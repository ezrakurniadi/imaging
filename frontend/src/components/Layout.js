import React from 'react';
import './Layout.css';

const Layout = ({ children }) => {
  return (
    <div className="layout">
      <header className="layout-header" role="banner">
        <h1>MedGemma Document Analysis</h1>
      </header>
      <main className="layout-main" role="main">
        {children}
      </main>
      <footer className="layout-footer" role="contentinfo">
        <p>&copy; 2025 Radiology Decision Support System</p>
      </footer>
    </div>
  );
};

export default Layout;