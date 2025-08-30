# app/services/__init__.py

from .document_service import DocumentService
from .analysis_service import AnalysisService

# Instantiate services
document_service = DocumentService()
analysis_service = AnalysisService()