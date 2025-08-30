import os
import sys
from app.services.analysis_service import analysis_service

def test_medgemma_analysis():
    # Get the path to the sample image
    image_path = os.path.join("upload", "images_medium_g99no21g16a.jpg")
    
    # Check if the file exists
    if not os.path.exists(image_path):
        print(f"Error: Image file {image_path} not found")
        return
    
    print(f"Testing MedGemma analysis with image: {image_path}")
    
    try:
        # Analyze the document
        result = analysis_service.analyze_document(image_path)
        
        # Print the results
        print("Analysis Result:")
        print(f"Status: {result['status']}")
        print(f"Document ID: {result['document_id']}")
        print(f"Confidence Score: {result['confidence_score']}")
        print("Extracted Data:")
        print(f"  Model Output: {result['extracted_data']['model_output']}")
        print(f"  Patient Name: {result['extracted_data']['patient_name']}")
        print(f"  Date of Birth: {result['extracted_data']['date_of_birth']}")
        print(f"  Medical Record Number: {result['extracted_data']['medical_record_number']}")
        print("  Test Results:")
        print(f"    Findings: {result['extracted_data']['test_results']['findings']}")
        
        print("\nTest completed successfully!")
        
    except Exception as e:
        print(f"Error during analysis: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_medgemma_analysis()