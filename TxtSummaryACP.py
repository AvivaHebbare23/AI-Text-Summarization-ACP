import requests
import json
from colorama import init, Fore, Style
# Initialize Colorama
init(autoreset=True)
# Hugging Face API endpoint and your token
API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
API_TOKEN = ""
headers = {
    "Authorization": f"Bearer {API_TOKEN}"
}
def summarize_text(text, min_length=30, max_length=100):
    payload = {
        "inputs": text,
        "parameters": {
            "min_length": min_length,
            "max_length": max_length
        }
    }
    print(Fore.YELLOW + "\n[Requesting summary from Hugging Face API...]")
    response = requests.post(API_URL, headers=headers, json=payload)
    if response.status_code == 200:
        summary = response.json()[0]['summary_text']
        return summary
    else:
        print(Fore.RED + f"Error: {response.status_code} - {response.text}")
        return None

def main():
    print(Fore.CYAN + Style.BRIGHT + "=== Text Summarization Tool ===\n")
    text = input("Enter text to summarize:\n\n")
    try:
        min_len = int(input("\nEnter minimum summary length: "))
        max_len = int(input("Enter maximum summary length: "))
    except ValueError:
        print(Fore.RED + "Invalid number. Using default lengths (30 & 150).")
        min_len = 30
        max_len = 150
    summary = summarize_text(text, min_len, max_len)
    if summary:
        print(Fore.GREEN + "\n=== Summary ===")
        print(Fore.WHITE + summary)

if __name__ == "__main__":
    main()