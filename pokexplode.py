import os
import sys
import subprocess
import time

def install_dependencies():
    """Checks and installs required python and node libraries."""
    print("[*] Checking dependencies...")
    
    # Check Python library
    try:
        import frida
    except ImportError:
        print("[!] Frida python library missing. Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "frida"])

    # Check Node.js and frida-compile
    if not os.path.exists("node_modules"):
        print("[!] node_modules missing. Initializing npm project...")
        subprocess.check_call("npm init -y", shell=True)
        subprocess.check_call("npm install frida-il2cpp-bridge", shell=True)
        subprocess.check_call("npm install -g frida-compile", shell=True)

def compile_script():
    """Compiles the TypeScript code into a single JS file for Frida."""
    if not os.path.exists("index.ts"):
        print("[-] Error: index.ts not found! Create it with your cheat code first.")
        sys.exit(1)
        
    print("[*] Compiling index.ts to cheat.js...")
    try:
        # Using npx to ensure frida-compile is found
        subprocess.check_call("npx frida-compile index.ts -o cheat.js", shell=True)
        print("[+] Compilation successful.")
    except subprocess.CalledProcessError:
        print("[-] Error during compilation. Check your TypeScript code.")
        sys.exit(1)

def run_frida():
    import frida # Import here after installation check
    package_name = "com.nianticlabs.pokemongo"
    
    try:
        device = frida.get_usb_device()
        print(f"[*] Spawning {package_name}...")
        pid = device.spawn([package_name])
        session = device.attach(pid)
        
        with open("cheat.js", "r", encoding="utf-8") as f:
            source = f.read()
            
        script = session.create_script(source)
        script.load()
        device.resume(pid)
        
        print("[+] Perfect Throw Active! Happy hunting (on alt accounts).")
        print("[*] Press Ctrl+C to stop.")
        sys.stdin.read()
        
    except Exception as e:
        print(f"[-] Frida Error: {e}")

if __name__ == "__main__":
    install_dependencies()
    compile_script()
    run_frida()
