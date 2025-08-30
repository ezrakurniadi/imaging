from fastapi import APIRouter, HTTPException
from typing import Dict, Any
import logging
from app.controllers.analysis_controller import analysis_controller

router = APIRouter(
    prefix="/analysis",
    tags=["analysis"]
)

@router.post("/process/{document_id}")
async def process_document(document_id: str) -> Dict[str, Any]:
    """
    Process a document using the analysis controller
    """
    try:
        logging.info(f"Processing document: {document_id}")
        result = analysis_controller.analyze_document(document_id)
        logging.info(f"Analysis result: {result}")
        if result["status"] == "success":
            return {"document_id": document_id, "status": "processed", "data": result["data"]}
        else:
            raise HTTPException(status_code=500, detail=result["message"])
    except Exception as e:
        logging.error(f"Error processing document: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail="Error processing document")

@router.get("/results/{document_id}")
async def get_analysis_results(document_id: str) -> Dict[str, Any]:
    """
    Get analysis results for a document
    """
    try:
        result = analysis_controller.analyze_document(document_id)
        if result["status"] == "success":
            return {"document_id": document_id, "status": "completed", "data": result["data"]}
        else:
            raise HTTPException(status_code=500, detail=result["message"])
    except Exception as e:
        logging.error(f"Error retrieving analysis results: {str(e)}")
        raise HTTPException(status_code=500, detail="Error retrieving analysis results")