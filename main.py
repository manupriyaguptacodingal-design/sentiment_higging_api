import requests
from config import api_key

# Correct Hugging Face model URL
api_url = "https://api-inference.huggingface.co/models/distilbert/distilbert-base-uncased-finetuned-sst-2-english"

# Replace with your Hugging Face API token
headers = {
    "Authorization": f"Bearer {api_key}"
}
# Sample text
text = "I love this movie! It was fantastic."

# Make POST request
response = requests.post(api_url, headers=headers, json={"inputs": text})

if response.status_code == 200:
    result = response.json()
    print(f"Sentiment: {result[0][0]['label']} with confidence score: {result[0][0]['score']}")
else:
    print(f"Error: {response.status_code}")
    print(f"Message: {response.text}")