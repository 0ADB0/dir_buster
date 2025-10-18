import requests
import sys

def check_directory(url, wordlist_path):
    try:
        with open(wordlist_path, 'r') as file:
            words = file.readlines()
            
        print(f"[+] Starting scan on: {url}")
        print(f"[+] Loaded {len(words)} words from {wordlist_path}\n")
        print("--- Results ---")
        
        found_count = 0
        
        for word in words:
            word = word.strip()
            
            test_url = f"{url}/{word}"
            
            try:
                response = requests.get(test_url, timeout=2, allow_redirects=False)
                
                if response.status_code != 404:
                    print(f"[FOUND] {test_url}  (Status Code: {response.status_code})")
                    found_count += 1
            
            except requests.exceptions.RequestException:
                pass
        
        print("---------------")
        print(f"\n[+] Scan complete. Found {found_count} interesting path(s).")

    except FileNotFoundError:
        print(f"Error: Wordlist file not found at: {wordlist_path}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

base_url = input("Enter the target URL : ")
wordlist_file = input("Enter the path to your wordlist : ")

if not base_url.startswith('http://') and not base_url.startswith('https://'):
    base_url = 'http://' + base_url

check_directory(base_url, wordlist_file)