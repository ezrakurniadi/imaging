import torch
from PIL import Image
import open_clip
from io import BytesIO
import requests
import os

# Load the BiomedCLIP model using open_clip
print("Loading model...")
# Use the correct model identifier with 'hf-hub:' prefix
model_id = "hf-hub:microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224"
model, _, transform = open_clip.create_model_and_transforms(model_id)
tokenizer = open_clip.get_tokenizer(model_id)

# Move model to GPU if available
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = model.to(device)
print(f"Model loaded successfully on {device}")

# Function to analyze medical image using BiomedCLIP
def analyze_medical_image(image_data: bytes) -> dict:
    try:
        # Load and preprocess the image
        image = Image.open(BytesIO(image_data)).convert("RGB")
        image = transform(image).unsqueeze(0).to(device)
        
        # Define candidate labels for medical imaging
        candidate_labels = [
            "normal chest X-ray",
            "pneumonia in chest X-ray",
            "lung cancer in CT scan",
            "brain tumor in MRI",
            "fractured bone in X-ray",
            "healthy organ",
            "abnormal medical imaging",
            "medical imaging with pathology"
        ]
        
        # Tokenize the candidate labels
        text = tokenizer(candidate_labels).to(device)
        
        # Encode image and text
        with torch.no_grad():
            image_features = model.encode_image(image)
            text_features = model.encode_text(text)
            image_features /= image_features.norm(dim=-1, keepdim=True)
            text_features /= text_features.norm(dim=-1, keepdim=True)
            
            # Calculate similarity
            similarity = (100.0 * image_features @ text_features.T).softmax(dim=-1)
            values, indices = similarity[0].topk(5)
            
        # Prepare results
        results = []
        for value, index in zip(values, indices):
            results.append({
                "label": candidate_labels[index],
                "confidence": float(value)
            })
            
        return {"success": True, "findings": results}
        
    except Exception as e:
        return {"success": False, "error": str(e)}

# Test the function with a sample image
if __name__ == "__main__":
    # Try to load a local sample image
    image_path = "upload/images_medium_g99no21g16a.jpg"
    
    if os.path.exists(image_path):
        print(f"Testing with local image: {image_path}")
        try:
            with open(image_path, "rb") as f:
                image_data = f.read()
            result = analyze_medical_image(image_data)
            print("Analysis result:")
            print(result)
        except Exception as e:
            print(f"Error analyzing local image: {e}")
    else:
        print(f"Local image file {image_path} not found")
        
        # Try with a mock image
        print("Creating a mock tensor for testing...")
        mock_image = torch.randn(3, 224, 224).unsqueeze(0).to(device)
        mock_text = tokenizer(["normal chest X-ray", "pneumonia in chest X-ray"]).to(device)
        
        with torch.no_grad():
            image_features = model.encode_image(mock_image)
            text_features = model.encode_text(mock_text)
            image_features /= image_features.norm(dim=-1, keepdim=True)
            text_features /= text_features.norm(dim=-1, keepdim=True)
            
            similarity = (100.0 * image_features @ text_features.T).softmax(dim=-1)
            values, indices = similarity[0].topk(2)
            
        print("Mock analysis result:")
        for value, index in zip(values, indices):
            print(f"Label: {['normal chest X-ray', 'pneumonia in chest X-ray'][index]}, Confidence: {value.item()}")