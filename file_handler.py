# File Handling + Exception Handling Challenge

def read_and_remix_file(input_file, output_file):
    """Reads text from input_file, adds line numbers ✨, and writes to output_file."""
    try:
        with open(input_file, "r") as infile:
            lines = infile.readlines()

        with open(output_file, "w") as outfile:
            for i, line in enumerate(lines, start=1):
                # Add line numbers + vibe ✨
                outfile.write(f"{i}. {line.strip()} 🚀\n")

        print(f"✅ File remixed successfully! Check out: {output_file}")

    except FileNotFoundError:
        print("❌ Bruh… that file doesn’t exist. Try again.")
    except PermissionError:
        print("🚫 No access! You don’t have permission to read/write this file.")
    except Exception as e:
        print(f"⚠️ Something went wrong: {e}")


def main():
    print("📖 Welcome to the File Remix Lab 🧪")
    filename = input("👉 Enter the filename you want to read: ")
    output = "remixed_output.txt"

    read_and_remix_file(filename, output)


if __name__ == "__main__":
    main()
