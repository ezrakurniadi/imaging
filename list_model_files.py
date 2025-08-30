from huggingface_hub import HfApi

# Initialize the Hugging Face API
api = HfApi()

# List files in the BiomedCLIP model repository
model_id = "microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224"
print(f"Listing files in {model_id}...")

try:
    files = api.list_repo_files(model_id)
    print("Files found:")
    for file in files:
        print(f"- {file}")
except Exception as e:
    print(f"Error listing files: {e}")