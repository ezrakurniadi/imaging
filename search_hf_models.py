from huggingface_hub import HfApi

# Initialize the Hugging Face API
api = HfApi()

# Search for models related to "medgemma"
print("Searching for models related to 'medgemma'...")
models = api.list_models(search="medgemma", limit=10)

print("Models found:")
for model in models:
    print(f"- {model.modelId}")

# Search for models related to "medical image analysis"
print("\nSearching for models related to 'medical image analysis'...")
models = api.list_models(search="medical image analysis", limit=10)

print("Models found:")
for model in models:
    print(f"- {model.modelId}")