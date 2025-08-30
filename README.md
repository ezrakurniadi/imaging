# MedGemma Document Analysis Application

A web application that allows users to upload medical images, have them analyzed by a local BiomedCLIP model via Hugging Face transformers, and view the results.

## Features

- Upload medical images for analysis
- Process images using the BiomedCLIP model via Hugging Face transformers and open_clip
- View analysis results with confidence scores and medical recommendations
- Secure storage of sensitive information using .env files

## Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: React
- **AI Models**: 
  - BiomedCLIP (via Hugging Face transformers and open_clip) for image analysis
  - PubMedBERT (via Hugging Face transformers) for text processing
- **Storage**: Temporary file storage

## Project Structure

```
app/
├── api/
│   ├── routes/
│   │   ├── documents.py
│   │   └── analysis.py
│   └── api.py
├── controllers/
│   ├── document_controller.py
│   ├── analysis_controller.py
│   └── __init__.py
├── services/
│   ├── document_service.py
│   ├── analysis_service.py
│   └── __init__.py
├── core/
│   ├── config.py
│   └── __init__.py
├── main.py
└── __init__.py
```

## Getting Started

1. Clone the repository
2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Create a `.env` file based on the `.env.template`
4. Run the application:
   ```
   uvicorn app.main:app --reload
   ```

## API Endpoints

- `POST /api/documents/upload` - Upload a document
- `GET /api/documents/download/{filename}` - Download a document
- `DELETE /api/documents/delete/{filename}` - Delete a document
- `POST /api/analysis/process/{document_id}` - Process a document
- `GET /api/analysis/results/{document_id}` - Get analysis results

## Environment Variables

- `TEMP_DIR` - Directory for temporary file storage
- `MAX_FILE_SIZE` - Maximum file size for uploads

## Contributing

1. Fork the repository
2. Create a new branch
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License.