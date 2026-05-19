from colorama import Fore, init
import hashlib
import os

# Start colorama
init(autoreset=True)

# Generate SHA256 hash
def generate_hash(file_path):

    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:

            while True:

                data = file.read(4096)

                if not data:
                    break

                sha256.update(data)

        return sha256.hexdigest()

    except FileNotFoundError:
        return None


# Heading
print(Fore.CYAN + "======================================")
print(Fore.GREEN + "   ShieldHash Integrity Checker")
print(Fore.YELLOW + " Cyber Security File Monitor")
print(Fore.CYAN + "======================================\n")


# User input
file_path = input(Fore.WHITE + "📂 Enter file path: ")

# Generate current hash
current_hash = generate_hash(file_path)

if current_hash is None:
    print(Fore.RED + "❌ File not found.")
    exit()

hash_file = "stored_hash.txt"

# First time setup
if not os.path.exists(hash_file):

    with open(hash_file, "w") as file:
        file.write(current_hash)

    print(Fore.GREEN + "\n✅ Original hash stored successfully!")
    print(Fore.YELLOW + "Run the program again to verify integrity.")

# Compare hashes
else:

    with open(hash_file, "r") as file:
        stored_hash = file.read()

    print(Fore.CYAN + "\n🔍 Checking file integrity...\n")

    if stored_hash == current_hash:

        print(Fore.GREEN + "✅ File Integrity Verified")
        print(Fore.GREEN + "File has NOT been modified.")

    else:

        print(Fore.RED + "🚨 WARNING: FILE TAMPERING DETECTED!")
        print(Fore.RED + "❌ File has been modified.")

        print(Fore.YELLOW + "\nOld Hash:")
        print(stored_hash)

        print(Fore.YELLOW + "\nNew Hash:")
        print(current_hash)

print(Fore.CYAN + "\n======================================")