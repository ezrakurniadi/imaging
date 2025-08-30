import torch
import os
from PIL import Image
import requests
from io import BytesIO
from transformers import AutoTokenizer, AutoModelForCausalLM
import open_clip
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)

class AnalysisService:
    def __init__(self):
        self.text_model = None
        self.text_tokenizer = None
        self.image_model = None
        self.image_tokenizer = None
        self.image_transform = None
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self._load_models()
    
    def _load_models(self):
        """Load the models with optimizations for memory usage"""
        try:
            logger.info("Loading text processing model...")
            
            # Use a model that works well for text generation
            text_model_id = "microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract-fulltext"
            
            # Load text model and tokenizer
            self.text_model = AutoModelForCausalLM.from_pretrained(
                text_model_id,
                is_decoder=True,  # Add this to make it work as a decoder
                add_cross_attention=True
            )
            self.text_tokenizer = AutoTokenizer.from_pretrained(text_model_id)
            
            # Add pad token if it doesn't exist
            if self.text_tokenizer.pad_token is None:
                self.text_tokenizer.pad_token = self.text_tokenizer.eos_token
            
            logger.info("Loading BiomedCLIP model...")
            
            # Load BiomedCLIP model for image analysis
            image_model_id = "hf-hub:microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224"
            self.image_model, self.image_transform, _ = open_clip.create_model_and_transforms(image_model_id)
            self.image_tokenizer = open_clip.get_tokenizer(image_model_id)
            
            # Move models to device
            self.text_model = self.text_model.to(self.device)
            self.image_model = self.image_model.to(self.device)
            
            logger.info("Models loaded successfully")
        except Exception as e:
            logger.error(f"Error loading models: {str(e)}")
            # Fallback to a simple response if models fail to load
            self.text_model = None
            self.text_tokenizer = None
            self.image_model = None
            self.image_tokenizer = None
            self.image_transform = None
    
    def analyze_image(self, image_data: bytes) -> Dict[str, Any]:
        """Analyze a medical image and return findings using BiomedCLIP"""
        try:
            if self.image_model is None or self.image_tokenizer is None or self.image_transform is None:
                return {
                    "findings": "Image analysis model not available",
                    "confidence": 0.0,
                    "recommendations": []
                }
            
            # Load and preprocess the image
            image = Image.open(BytesIO(image_data)).convert("RGB")
            image = self.image_transform(image).unsqueeze(0).to(self.device)
            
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
            text = self.image_tokenizer(candidate_labels).to(self.device)
            
            # Encode image and text
            with torch.no_grad():
                image_features = self.image_model.encode_image(image)
                text_features = self.image_model.encode_text(text)
                image_features /= image_features.norm(dim=-1, keepdim=True)
                text_features /= text_features.norm(dim=-1, keepdim=True)
                
                # Calculate similarity
                similarity = (100.0 * image_features @ text_features.T).softmax(dim=-1)
                values, indices = similarity[0].topk(5)
                
            # Prepare results
            findings = []
            recommendations = []
            
            for value, index in zip(values, indices):
                label = candidate_labels[index]
                confidence = float(value)
                findings.append({
                    "label": label,
                    "confidence": confidence
                })
                
                # Generate recommendations based on findings
                if "pneumonia" in label.lower() and confidence > 0.3:
                    recommendations.extend([
                        "Immediate consultation with a pulmonologist recommended",
                        "Consider chest CT scan for detailed evaluation",
                        "Monitor oxygen saturation levels"
                    ])
                elif "cancer" in label.lower() and confidence > 0.3:
                    recommendations.extend([
                        "Urgent oncology consultation required",
                        "Consider biopsy for definitive diagnosis",
                        "Evaluate need for PET scan"
                    ])
                elif "tumor" in label.lower() and confidence > 0.3:
                    recommendations.extend([
                        "Neurosurgery consultation recommended",
                        "Consider MRI with contrast for better characterization",
                        "Evaluate for metastatic disease"
                    ])
                elif "fracture" in label.lower() and confidence > 0.3:
                    recommendations.extend([
                        "Orthopedic consultation recommended",
                        "Consider additional views or CT scan for better evaluation",
                        "Monitor for signs of complications"
                    ])
            
            # If no high-confidence findings, provide general recommendations
            if not recommendations:
                recommendations = [
                    "Review with a medical professional",
                    "Consider additional imaging if needed"
                ]
            
            return {
                "findings": findings,
                "confidence": float(values[0]) if len(values) > 0 else 0.0,
                "recommendations": list(set(recommendations))  # Remove duplicates
            }
        except Exception as e:
            logger.error(f"Error analyzing image: {str(e)}")
            return {
                "findings": "Error occurred during analysis",
                "confidence": 0.0,
                "recommendations": []
            }
    
    def process_query(self, query: str) -> Dict[str, Any]:
        """Process a text query using the PubMedBERT model"""
        try:
            if self.text_model is None or self.text_tokenizer is None:
                return {
                    "response": "Text processing model not available",
                    "confidence": 0.0
                }
            
            # Tokenize the input
            inputs = self.text_tokenizer(query, return_tensors="pt", padding=True, truncation=True).to(self.device)
            
            # Generate response (limiting the length for faster response)
            with torch.no_grad():
                outputs = self.text_model.generate(
                    **inputs,
                    max_new_tokens=100,
                    num_return_sequences=1,
                    pad_token_id=self.text_tokenizer.pad_token_id,
                    do_sample=True,
                    temperature=0.7
                )
            
            # Decode the response
            response = self.text_tokenizer.decode(outputs[0], skip_special_tokens=True)
            
            # Remove the input prompt from the response if it's included
            if response.startswith(query):
                response = response[len(query):].strip()
            
            return {
                "response": response,
                "confidence": 0.9
            }
        except Exception as e:
            logger.error(f"Error processing query: {str(e)}")
            return {
                "response": "Error occurred during processing",
                "confidence": 0.0
            }
    
    def analyze_document(self, file_path: str) -> Dict[str, Any]:
        """Analyze a document based on its file type"""
        try:
            logger.info(f"Analyzing document: {file_path}")
            
            # Check if file exists
            if not os.path.exists(file_path):
                logger.error(f"File not found: {file_path}")
                return {
                    "status": "error",
                    "message": f"File not found: {file_path}"
                }
            
            # Get file extension
            _, ext = os.path.splitext(file_path)
            ext = ext.lower()
            logger.info(f"File extension: {ext}")
            
            # Handle image files
            if ext in ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.gif']:
                logger.info("Processing as image file")
                with open(file_path, "rb") as f:
                    image_data = f.read()
                result = self.analyze_image(image_data)
                result["image_path"] = file_path
                logger.info("Image analysis completed")
                return {
                    "status": "success",
                    "data": result,
                    "type": "image"
                }
            
            # Handle text files
            elif ext in ['.txt', '.md', '.csv']:
                logger.info("Processing as text file")
                with open(file_path, "r", encoding="utf-8") as f:
                    text_content = f.read()
                result = self.process_query(text_content)
                logger.info("Text processing completed")
                return {
                    "status": "success",
                    "data": result,
                    "type": "text"
                }
            
            # Unsupported file type
            else:
                logger.error(f"Unsupported file type: {ext}")
                return {
                    "status": "error",
                    "message": f"Unsupported file type: {ext}"
                }
                
        except Exception as e:
            logger.error(f"Error analyzing document: {str(e)}", exc_info=True)
            return {
                "status": "error",
                "message": f"Error analyzing document: {str(e)}"
            }

# Create a singleton instance
analysis_service = AnalysisService()