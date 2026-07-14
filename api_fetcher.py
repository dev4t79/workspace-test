import requests
import sys

def fetch_github_profile(username):
    # Define the target API endpoint
    url = f"https://api.github.com/users/{username}"
    
    print(f"[*] Initiating request to {url}...")
    
    try:
        # Execute the HTTP GET request
        response = requests.get(url, timeout=5)
        
        # Halt execution if the server returns a 404 (Not Found) or 500 (Server Error)
        response.raise_for_status()
        
        # Parse the JSON payload into a Python dictionary
        data = response.json()
        
        # Extract and print specific data points
        print("\n[+] TARGET ACQUIRED:")
        print(f"    Name: {data.get('name', 'N/A')}")
        print(f"    Public Repos: {data.get('public_repos', 0)}")
        print(f"    Followers: {data.get('followers', 0)}")
        
    except requests.exceptions.HTTPError as errh:
        print(f"[-] HTTP Error: {errh}")
    except requests.exceptions.ConnectionError:
        print("[-] Fatal: Connection refused. Check your network.")
    except requests.exceptions.Timeout:
        print("[-] Fatal: The request timed out.")

if __name__ == "__main__":
    target_user = input("Enter a GitHub username to recon (e.g., torvalds): ").strip()
    
    if target_user:
        fetch_github_profile(target_user)
    else:
        print("[-] Input void. Halting.")
        sys.exit(1)
