from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from app.controllers.document_controller import document_controller
import logging
import os
from app.core.config import settings

router = APIRouter(
    prefix="/documents",
    tags=["documents"]
)

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    """
    Upload a document for analysis
    """
    try:
        logging.info(f"Received upload request")
        logging.info(f"File filename: {file.filename}")
        logging.info(f"File content_type: {file.content_type}")
        logging.info(f"File size: {file.size}")
        
        # Check if file is valid
        if not file.filename:
            logging.error("No filename provided")
            raise HTTPException(status_code=400, detail="No filename provided")
            
        contents = await file.read()
        logging.info(f"Read contents size: {len(contents)} bytes")
        
        # Check if file has content
        if len(contents) == 0:
            logging.error("File is empty")
            raise HTTPException(status_code=400, detail="File is empty")
        
        result = document_controller.upload_document(contents, file.filename)
        logging.info(f"Upload result: {result}")
        
        if result["status"] == "success":
            return {"filename": file.filename, "file_path": result["file_path"], "message": "File uploaded successfully"}
        else:
            logging.error(f"Upload failed: {result['message']}")
            raise HTTPException(status_code=500, detail=result["message"])
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        logging.error(f"Error uploading document: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail="Error uploading document")

@router.get("/download/{filename}")
async def download_document(filename: str):
    """
    Download a document
    """
    try:
        file_data = document_controller.get_document(filename)
        if file_data is None:
            raise HTTPException(status_code=404, detail="File not found")
        return {"filename": filename, "content": file_data}
    except Exception as e:
        logging.error(f"Error downloading document: {str(e)}")
        raise HTTPException(status_code=500, detail="Error downloading document")

@router.delete("/delete/{filename}")
async def delete_document(filename: str):
    """
    Delete a document
    """
    try:
        result = document_controller.delete_document(filename)
        if result["status"] == "success":
            return {"message": "File deleted successfully"}
        elif result["status"] == "error" and "not found" in result["message"].lower():
            raise HTTPException(status_code=404, detail="File not found")
        else:
            raise HTTPException(status_code=500, detail=result["message"])
    except Exception as e:
        logging.error(f"Error deleting document: {str(e)}")
        raise HTTPException(status_code=500, detail="Error deleting document")

@router.get("/image/{filename}")
async def get_image(filename: str):
    """
    Serve an image from the temp directory
    """
    try:
        # Use the document controller to get the file path
        file_path = document_controller.get_document_path(filename)
        if not file_path or not os.path.exists(file_path):
            raise HTTPException(status_code=404, detail="Image not found")
        
        # Check if it's an image file
        _, ext = os.path.splitext(filename)
        if ext.lower() not in ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.gif']:
            raise HTTPException(status_code=400, detail="File is not an image")
        
        # Return the image
        return FileResponse(file_path)
    except Exception as e:
        logging.error(f"Error serving image: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error serving image: {str(e)}")