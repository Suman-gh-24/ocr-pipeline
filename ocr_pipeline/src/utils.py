import os

def get_image_files(input_path):
    """
    Retrieve a list of image files from a file or directory.
    """
    valid_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff')
    
    if os.path.isfile(input_path):
        if input_path.lower().endswith(valid_extensions):
            return [input_path]
        return []
    
    if os.path.isdir(input_path):
        files = []
        for f in os.listdir(input_path):
            if f.lower().endswith(valid_extensions):
                files.append(os.path.join(input_path, f))
        return sorted(files)
    
    return []

def save_text(text, output_path):
    """Save text to a file."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(text)
