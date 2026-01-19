
import os
import hashlib
import pathlib
import argparse
from PIL import Image
from collections import defaultdict

HashableImageExtensions = ('.jpg', '.jpeg', '.png', '.gif', '.bmp')
NonHashableImageExtensions = ('.svg', '.pdf')
ExcludedDirectories = ['Pods']

def human_readable_size(size, decimal_places=2):
    for unit in ['B', 'KB', 'MB', 'GB', 'TB', 'PB']:
        if size < 1024.0 or unit == 'PB':
            break
        size /= 1024.0
    return f"{size:.{decimal_places}f} {unit}"

def calculate_image_hash(image_path):
    """
    Calculate a hash for an image file.
    """
    with open(image_path, 'rb') as f:
        image_data = f.read()
        return hashlib.md5(image_data).hexdigest()

def find_duplicate_images_with_size(root_dir, excluded_directories):
    """
    Find duplicate images with the exact same size in the given directory and its subdirectories.
    """
    image_hashes = defaultdict(list)
    image_sizes = defaultdict(list)

    for root, dirs, files in os.walk(root_dir, topdown=True):
        dirs[:] = [d for d in dirs if d not in excluded_directories]
        for file in files:
            if file.lower().endswith(HashableImageExtensions):
                image_path = os.path.join(root, file)
                with Image.open(image_path) as img:
                    image_size = img.size
                image_hash = calculate_image_hash(image_path)
                image_hashes[image_hash].append(image_path)
                image_sizes[image_hash].append(image_size)
            elif file.lower().endswith(NonHashableImageExtensions):
                image_path = os.path.join(root, file)
                image_size = os.path.getsize(image_path)
                with open(image_path, 'rb') as f:
                    image_hash = f.read()
                    image_hashes[image_hash].append(image_path)
                    image_sizes[image_hash].append(image_size)

    duplicate_images = {hash: paths for hash, paths in image_hashes.items() if len(paths) > 1 and len(set(image_sizes[hash])) == 1}
    return duplicate_images

def generate_html_for_duplicates(duplicate_images):
    """
    Generate an HTML file to display duplicate images for comparison.
    """
    html_content = "<html><head><style>table {border-collapse: collapse;} table, th, td {border: 1px solid black; padding: 10px;} img {max-width: 200px;}</style></head><body>"

    total_size = calculate_total_size_for_duplicates(duplicate_images)
    html_content += f"<h2>{len(duplicate_images)} duplicate images</h2>"
    html_content += f"<h2>Total size: {human_readable_size(total_size)}</h2>"

    i = 1
    for _, image_paths in duplicate_images.items():
        html_content += f"<h3>{i}. Duplicate Images</h3>"
        html_content += "<table><tr><th>Image</th><th>Location</th></tr>"
        for image_path in image_paths:
            html_content += f"<tr><td><img src='{image_path}'></td><td>{image_path}</td></tr>"
        html_content += "</table><br>"
        i+=1

    html_content += "</body></html>"

    with open("duplicate_images.html", "w") as html_file:
        html_file.write(html_content)

def calculate_total_size_for_duplicates(duplicate_images):
    total = 0.0
    for _, image_paths in duplicate_images.items():
        for image_path in image_paths:
            total += os.path.getsize(image_path)
    return total

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Find duplicate images in directory')
    parser.add_argument('--path', type=pathlib.Path, required=True,
                        help='directory to find duplicates in')

    args = parser.parse_args()
    project_location = args.path

    if os.path.isdir(project_location):
        duplicate_images = find_duplicate_images_with_size(project_location, ExcludedDirectories)

        if duplicate_images:
            generate_html_for_duplicates(duplicate_images)
            total_size = calculate_total_size_for_duplicates(duplicate_images)
            print(f"{len(duplicate_images)} duplicate images found. Open 'duplicate_images.html' in your web browser to compare.")
            print(f"Total size: {human_readable_size(total_size)}.")
        else:
            print("No duplicate images with the exact same size found in the specified directory.")
    else:
        print("Invalid directory. Please provide a valid directory.")
