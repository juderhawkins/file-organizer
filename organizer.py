from pathlib import Path
import sys

EXTENSIONS = {
    ".pdf": "documents",
    ".doc": "documents",
    ".docx": "documents",
    ".txt": "documents",
    ".jpg": "images",
    ".jpeg": "images",
    ".png": "images",
    ".gif": "images",
    ".mp3": "audio",
    ".wav": "audio",
    ".flac": "audio",
}

counts = {}

def get_unique_destination(folder, filename):
    """
    Find a unique filename in the folder.
    If 'report.pdf' exists, try 'report_1.pdf', 'report_2.pdf', etc.
    """
    destination = folder / filename
    
    # If file doesn't exist, use it as-is
    if not destination.exists():
        return destination
    
    # File exists — split name and extension
    stem = Path(filename).stem      # "report"
    suffix = Path(filename).suffix  # ".pdf"
    
    # Try report_1.pdf, report_2.pdf, etc.
    counter = 1
    while True:
        new_name = f"{stem}_{counter}{suffix}"
        destination = folder / new_name
        
        if not destination.exists():
            return destination
        
        counter += 1

# Check for command line argument
if len(sys.argv) < 2:
    print("Usage: python organizer.py <folder_path>")
    print("Example: python organizer.py ~/Downloads")
    sys.exit(1)

target = Path(sys.argv[1]).expanduser()

# Safety checks
if not target.exists():
    print(f"Error: Folder '{target}' doesn't exist")
    sys.exit(1)

if not target.is_dir():
    print(f"Error: '{target}' is not a folder")
    sys.exit(1)

print(f"Organizing: {target}\n")

# Process each file
for item in target.iterdir():
    if item.is_file():
        ext = item.suffix.lower()
        category = EXTENSIONS.get(ext, "unknown")
        
        # Update counter
        counts[category] = counts.get(category, 0) + 1
        
        # Create category folder
        category_folder = target / category
        category_folder.mkdir(exist_ok=True)
        
        # Get unique destination (handles duplicates)
        destination = get_unique_destination(category_folder, item.name)
        
        # Show what we're doing
        if destination.name != item.name:
            print(f"{item.name:30} => {category}/{destination.name}")
        else:
            print(f"{item.name:30} => {category}")
        
        # Move the file
        item.rename(destination)

# Print summary
print("\n--- Summary ---")
for category, count in counts.items():
    print(f"{category}: {count} files")

print("\nDone!")