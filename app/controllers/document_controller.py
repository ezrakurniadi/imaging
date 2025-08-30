import os
from typing import Optional
from app.services.document_service import document_service
from app.core.config import settings


class DocumentController:
    """
    Controller for handling document-related operations
    """
    
    def __init__(self):
        self.document_service = document_service
    
    def upload_document(self, file_content: bytes, filename: str) -> dict:
        """
        Upload a document and save it to the temporary directory
        
        Args:
            file_content: The content of the file as bytes
            filename: The name of the file
            
        Returns:
            dict: A dictionary containing the result of the operation
        """
        try:
            # Save the document using the document service
            file_path = self.document_service.save_document(file_content, filename)
            
            return {
                "status": "success",
                "message": "Document uploaded successfully",
                "file_path": file_path,
                "filename": filename
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"Failed to upload document: {str(e)}"
            }
    
    def get_document(self, filename: str) -> Optional[bytes]:
        """
        Retrieve a document
        
        Args:
            filename: The name of the file
            
        Returns:
            bytes: The content of the file, or None if not found
        """
        return self.document_service.get_document(filename)
    
    def delete_document(self, filename: str) -> dict:
        """
        Delete a document
        
        Args:
            filename: The name of the file
            
        Returns:
            dict: A dictionary containing the result of the operation
        """
        try:
            success = self.document_service.delete_document(filename)
            
            if success:
                return {
                    "status": "success",
                    "message": "Document deleted successfully"
                }
            else:
                return {
                    "status": "error",
                    "message": "Document not found"
                }
        except Exception as e:
            return {
                "status": "error",
                "message": f"Failed to delete document: {str(e)}"
            }

    def get_document_path(self, filename: str) -> Optional[str]:
        """
        Get the path to a document
        
        Args:
            filename: The name of the file
            
        Returns:
            The path to the file, or None if not found
        """
        return self.document_service.get_document_path(filename)


# Create a global instance of the controller
document_controller = DocumentController()