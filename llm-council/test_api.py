
import asyncio
import os
from dotenv import load_dotenv
import backend.config as config
from backend.openrouter import query_model

# Load environment variables
load_dotenv()

async def test_models():
    print(f"Testing with API Key: {os.getenv('OPENROUTER_API_KEY')[:5]}...")
    
    models_to_test = config.COUNCIL_MODELS + [config.CHAIRMAN_MODEL]
    # Remove duplicates
    models_to_test = list(set(models_to_test))
    
    print(f"\nTesting {len(models_to_test)} models: {models_to_test}\n")
    
    for model in models_to_test:
        print(f"Testing {model}...", end="", flush=True)
        try:
            response = await query_model(
                model=model,
                messages=[{"role": "user", "content": "Say hello briefly."}]
            )
            
            if response:
                print(f" ✅ Success")
            else:
                print(f" ❌ Failed (check logs/console)")
        except Exception as e:
             print(f" ❌ Exception: {e}")

if __name__ == "__main__":
    asyncio.run(test_models())
