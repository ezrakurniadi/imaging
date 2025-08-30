import sys
import os

# Add the parent directory to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Mock the config import to avoid pydantic issues
import unittest.mock as mock
import sys

# Mock the config module
sys.modules['app.core.config'] = mock.MagicMock()

# Now we can import our service
from app.services.analysis_service import AnalysisService

def test_text_query():
    """Test the text query processing"""
    print("Testing text query processing...")
    
    # Create an instance of the service
    service = AnalysisService()
    
    # Test with a medical-related query
    query = "What are the symptoms of diabetes?"
    result = service.process_query(query)
    
    print(f"Query: {query}")
    print(f"Response: {result['response']}")
    print(f"Confidence: {result['confidence']}")
    print()

def test_image_analysis():
    """Test the image analysis with a real image file"""
    print("Testing image analysis with real image...")
    
    # Create an instance of the service
    service = AnalysisService()
    
    # Use a real image file
    image_path = "upload/images_medium_g99no21g16a.jpg"
    
    if os.path.exists(image_path):
        with open(image_path, "rb") as f:
            image_data = f.read()
        result = service.analyze_image(image_data)
        
        print(f"Findings: {result['findings']}")
        print(f"Confidence: {result['confidence']}")
        print(f"Recommendations: {result['recommendations']}")
    else:
        print(f"Image file {image_path} not found. Skipping image analysis test.")
    print()

if __name__ == "__main__":
    print("Testing Analysis Service")
    print("=" * 30)
    
    test_text_query()
    test_image_analysis()
    
    print("Testing completed.")