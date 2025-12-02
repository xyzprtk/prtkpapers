import os

def rename_wallpapers(directory_path):
    """
    Renames all image files in a specified directory to sequential numbers
    (e.g., 1.jpg, 2.png, 3.jpg) while preserving their original extensions.
    """
    
    # --- IMPORTANT ---
    # Change this path to the folder containing your wallpapers
    # Example for Windows: r'C:\Users\YourName\Pictures\Wallpapers'
    # Example for macOS/Linux: '/home/YourName/Pictures/Wallpapers'
    
    # We'll use the provided directory_path argument
    
    # List of image extensions to look for. You can add more if needed.
    image_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp', '.tiff')
    
    count = 1
    
    try:
        # Get a sorted list of files to have a consistent order
        # You can change the sorting key if needed (e.g., by modification time)
        # For now, it just sorts alphabetically
        files = sorted(os.listdir(directory_path))
        
        for filename in files:
            # Check if the file has one of the specified image extensions
            if filename.lower().endswith(image_extensions):
                
                # Get the file extension (e.g., ".jpg")
                extension = os.path.splitext(filename)[1]
                
                # Create the new filename
                new_name = f"{count}{extension}"
                
                # Get the full old and new file paths
                old_path = os.path.join(directory_path, filename)
                new_path = os.path.join(directory_path, new_name)
                
                # Rename the file
                try:
                    os.rename(old_path, new_path)
                    print(f"Renamed: {filename}  ->  {new_name}")
                    
                    # Increment the counter ONLY after a successful rename
                    count += 1
                    
                except FileExistsError:
                    print(f"Error: Could not rename {filename}. "
                          f"File {new_name} already exists.")
                except Exception as e:
                    print(f"Error renaming {filename}: {e}")

        print(f"\nDone! Renamed {count - 1} image files.")

    except FileNotFoundError:
        print(f"Error: The directory was not found.")
        print(f"Please check this path: {directory_path}")
    except Exception as e:
        print(f"An error occurred: {e}")

# --- HOW TO RUN ---
# 1. Enter the path to your wallpaper folder below
# 2. Run the script

if __name__ == "__main__":
    # ⬇️⬇️⬇️ EDIT THIS LINE ⬇️⬇️⬇️
    path_to_my_wallpapers = r'/home/prtk/Pictures/Wallpapers'
    # ⬆️⬆️⬆️ EDIT THIS LINE ⬆️⬆️⬆️
    
    rename_wallpapers(path_to_my_wallpapers)
