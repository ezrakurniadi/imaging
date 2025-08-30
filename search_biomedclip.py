from huggingface_hub import HfApi

# Initialize the Hugging Face API
api = HfApi()

# Search for models related to "BiomedCLIP"
print("Searching for models related to 'BiomedCLIP'...")
models = api.list_models(search="BiomedCLIP", limit=10)

print("Models found:")
for model in models:
    print(f"- {model.modelId}")