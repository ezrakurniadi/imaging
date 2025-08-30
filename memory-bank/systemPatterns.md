# System Patterns *Optional*

This file documents recurring patterns and standards used in the project.
It is optional, but recommended to be updated as the project evolves.
2025-08-29 07:17:17 - Log of updates made.

*

## Coding Patterns

* Use .env files to securely store sensitive or confidential information, including but not limited to credentials (e.g., API keys, passwords), base URLs, database connection strings, and any other environment-specific configurations.
* Always exclude .env files from version control.
* Consider using tools like dotenv for loading environment variables.
* Validate and rotate environment values periodically to maintain best practices.

## Architectural Patterns

* Backend Structure:
  - Use FastAPI APIRouter patterns for modular routing
  - Implement proper separation of concerns with controllers and services layers
  - Organize API endpoints following RESTful principles
  - Use dependency injection for better testability and maintainability

* Frontend Structure:
  - Implement best practice React application structure
  - Organize components in a hierarchical folder structure
  - Use context API or Redux for state management
  - Follow industry standards for file organization and naming conventions
  - Implement scalable folder architecture for maintainability and code reusability

## Testing Patterns

* All scripts, whether it is test script, seed script or any script should be centralized to script folder with clear naming pattern in the prefix. Naming pattern is test_, seed_, script_.


## Documentation Patterns

* All documentation should be centralized in docs folder using .md format

* 2025-08-29 08:48:16 - [Testing Patterns] Implemented comprehensive backend testing protocols to validate functionality. These protocols include unit testing for controllers and services, integration testing for API endpoints, and error handling validation. All tests must pass before proceeding with frontend development and integration.

[2025-08-29 16:05:00] - Evaluating the feasibility of using MedGemma model directly with Hugging Face transformers instead of Ollama for medical imaging analysis. This approach would eliminate the need for Ollama as a separate service and allow direct integration of the model into the Python application.
[2025-08-29 14:44:51] - [Frontend Development Patterns] Implemented responsive UI components using CSS media queries, conducted cross-browser compatibility testing with Selenium WebDriver, performed accessibility audits with React Testing Library, integrated automated testing frameworks including Jest and React Testing Library, optimized performance metrics with Lighthouse CI, and ensured seamless user experience across all devices and platforms using React Hook Form and Yup for form validation.

[2025-08-29 10:23:00] - Implemented vision-language model integration pattern using BiomedCLIP (microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224) via Hugging Face transformers and open_clip library for medical image analysis.

[2025-08-29 17:33:00] - Completed migration from Ollama-based MedGemma model to Hugging Face transformers with BiomedCLIP model integration. Updated all system patterns to reflect the current implementation using FastAPI and Hugging Face transformers with BiomedCLIP model.

[2025-08-29 11:20:25] - Implemented two-column responsive layout pattern for the main application page. Left column contains input components (DocumentUpload and DocumentList), right column displays AnalysisResults. Layout switches to single column on mobile devices.

[2025-08-29 11:37:17] - Added progress indicator pattern for long-running operations. Added image display pattern for showing original images alongside analysis results. Implemented image serving API endpoint for secure image access.
