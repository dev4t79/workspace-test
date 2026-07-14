import webbrowser
import sys

def initialize_assistant():
    # Google indexes active sessions starting at 0.
    # 0 = Primary Account | 1 = Secondary Account | 2 = Tertiary Account
    ACCOUNT_INDEX = 1
    
    # Inject the authuser parameter into the URL payload
    target_url = f"https://gemini.google.com/app?authuser={ACCOUNT_INDEX}"
    
    print(f"[*] Issuing system call to default browser...")
    print(f"    -> Target: {target_url}")
    
    try:
        if not webbrowser.open(target_url):
            print("[-] Error: No graphical web browser detected by the OS.")
            sys.exit(1)
        print(f"[+] Browser launched successfully, routing to Account Index {ACCOUNT_INDEX}.")
    except Exception as e:
        print(f"[-] Fatal exception during browser execution: {e}")
        sys.exit(1)

if __name__ == "__main__":
    initialize_assistant()
