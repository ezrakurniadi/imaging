from typing import Dict, Any
from app.services.analysis_service import analysis_service
from app.services.document_service import document_service


class AnalysisController:
    """
    Controller for handling analysis-related operations
    """
    
    def __init__(self):
        self.analysis_service = analysis_service
        self.document_service = document_service
    
    def analyze_document(self, filename: str) -> Dict[str, Any]:
        """
        Analyze a document and extract key-value pairs
        
        Args:
            filename: The name of the file to analyze
            
        Returns:
            Dict containing analysis results
            
        Raises:
            Exception: If there's an error during analysis
        """
        try:
            # Get the document path
            file_path = self.document_service.get_document_path(filename)
            
            if not file_path:
                return {
                    "status": "error",
                    "message": "Document not found"
                }
            
            # Analyze the document using the analysis service
            result = self.analysis_service.analyze_document(file_path)
            
            # Check if the analysis was successful
            if result["status"] == "success":
                return {
                    "status": "success",
                    "message": "Document analyzed successfully",
                    "data": result["data"]
                }
            else:
                return {
                    "status": "error",
                    "message": result["message"]
                }
        except Exception as e:
            return {
                "status": "error",
                "message": f"Failed to analyze document: {str(e)}"
            }


# Create a global instance of the controller
analysis_controller = AnalysisController()