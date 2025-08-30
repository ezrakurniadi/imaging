try:
    from pydantic_settings import BaseSettings
    print("pydantic-settings import successful")
except Exception as e:
    print(f"Error importing pydantic-settings: {e}")
    import traceback
    traceback.print_exc()