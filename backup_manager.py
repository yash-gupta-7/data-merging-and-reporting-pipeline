import argparse
import shutil
from pathlib import Path
from datetime import datetime

def setup_argparse():
    parser = argparse.ArgumentParser(description="Automated file backups with rotation.")
    parser.add_argument("source_directory", help="The directory containing the files to backup.")
    parser.add_argument("backup_directory", help="The directory to store the backups.")
    return parser.parse_args()

def log_operation(message, log_file="backup_log.txt"):
    try:
        with open(log_file, "a", encoding="utf-8") as f:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"[{timestamp}] {message}\n")
    except Exception as e:
        print(f"Error writing to log: {e}")

def main():
    args = setup_argparse()
    source_dir = Path(args.source_directory)
    backup_dir = Path(args.backup_directory)

    # Validate source directory
    if not source_dir.is_dir():
        print(f"Error: Source directory '{source_dir}' does not exist or is not a directory.")
        return

    # Create backup directory if it doesn't exist
    backup_dir.mkdir(parents=True, exist_ok=True)
    
    log_operation(f"Started backup process from '{source_dir}' to '{backup_dir}'")

    # Extensions to backup
    extensions_to_backup = {".csv", ".json"}
    
    # Process files in source directory
    for file_path in source_dir.iterdir():
        if file_path.is_file() and file_path.suffix.lower() in extensions_to_backup:
            # Generate timestamp suffix
            # Example target: sales_20250118_143000.csv
            timestamp_suffix = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_filename = f"{file_path.stem}_{timestamp_suffix}{file_path.suffix}"
            backup_path = backup_dir / backup_filename
            
            try:
                # Copy file using shutil.copy2 to preserve metadata
                shutil.copy2(file_path, backup_path)
                log_operation(f"Backed up '{file_path.name}' to '{backup_filename}'")
                
                # Manage rotation (keep only last 5 backups per original file)
                manage_rotation(file_path.name, backup_dir)
                
            except Exception as e:
                log_operation(f"Error backing up '{file_path.name}': {e}")
                
    log_operation("Backup process completed.")

def manage_rotation(original_filename, backup_dir):
    # Extract original base name and extension
    original_path = Path(original_filename)
    base_name = original_path.stem
    extension = original_path.suffix
    
    # Find all backups for this original file
    # We match files that start with base_name + "_" and end with the extension
    backups = []
    for file_path in backup_dir.iterdir():
        if file_path.is_file() and file_path.name.startswith(f"{base_name}_") and file_path.name.endswith(extension):
            backups.append(file_path)
            
    # If more than 5 backups, sort by modification time (or name since it contains timestamp) and delete oldest
    if len(backups) > 5:
        # Sort by name, which includes the timestamp so alphabetical sort works well
        # Example: sales_20250118_143000.csv
        backups.sort(key=lambda x: x.name)
        
        # Calculate how many to delete
        num_to_delete = len(backups) - 5
        
        for i in range(num_to_delete):
            oldest_backup = backups[i]
            try:
                oldest_backup.unlink() # Delete the file using pathlib.unlink()
                log_operation(f"Deleted old backup: '{oldest_backup.name}' (Rotation limit: 5)")
            except Exception as e:
                log_operation(f"Error deleting old backup '{oldest_backup.name}': {e}")

if __name__ == "__main__":
    main()
