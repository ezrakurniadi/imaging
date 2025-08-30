import os
import shutil
import logging
from typing import Optional
from app.core.config import settings

class DocumentService:
    """
    Service class for handling document operations
    """

    def __init__(self):
        # Ensure temp directory exists
        if not os.path.exists(settings.TEMP_DIR):
            os.makedirs(settings.TEMP_DIR)

    def save_document(self, file_content: bytes, filename: str) -> str:
        """
        Save a document to the temporary directory

        Args:
            file_content: The content of the file as bytes
            filename: The name of the file

        Returns:
            str: The path to the saved file

        Raises:
            Exception: If there's an error saving the file
        """
        try:
            logging.info(f"Saving document: {filename}")
            logging.info(f"File size: {len(file_content) if file_content else 0} bytes")
            logging.info(f"TEMP_DIR: {settings.TEMP_DIR}")
            
            # Ensure temp directory exists
            if not os.path.exists(settings.TEMP_DIR):
                logging.info(f"Creating temp directory: {settings.TEMP_DIR}")
                os.makedirs(settings.TEMP_DIR)
            
            file_path = os.path.join(settings.TEMP_DIR, filename)
            logging.info(f"Saving to path: {file_path}")
            
            with open(file_path, "wb") as buffer:
                buffer.write(file_content)
            
            logging.info(f"Document saved successfully: {file_path}")
            return file_path
        except Exception as e:
            logging.error(f"Error saving document: {str(e)}")
            raise Exception(f"Error saving document: {str(e)}")

    def get_document_path(self, filename: str) -> Optional[str]:
        """
        Get the path to a document

        Args:
            filename: The name of the file

        Returns:
            str: The path to the file, or None if not found
        """
        file_path = os.path.join(settings.TEMP_DIR, filename)
        logging.info(f"Looking for file: {file_path}")
        logging.info(f"File exists: {os.path.exists(file_path)}")
        if os.path.exists(file_path):
            return file_path
        return None

    def delete_document(self, filename: str) -> bool:
        """
        Delete a document

        Args:
            filename: The name of the file

        Returns:
            bool: True if deleted, False if not found
        """
        file_path = self.get_document_path(filename)
        if file_path and os.path.exists(file_path):
            os.remove(file_path)
            return True
        return False


# Create a global instance of the service
document_service = DocumentService()