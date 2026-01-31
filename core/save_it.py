import os
import errno
from typing import List, Optional


def save_func(final_urls: List[str], outfile: Optional[str], domain: str) -> None:
    """
    Save extracted URLs to a file.
    
    Args:
        final_urls: List of URLs to save
        outfile: Output filename (optional, defaults to output/{domain}.txt)
        domain: Domain name (used for default output filename)
    """
    # Determine output file path
    if outfile:
        if "/" in outfile:
            # User provided full/relative path
            filename = f'{outfile}'
        else: 
            # Filename only - save to output directory
            filename = f'output/{outfile}'
    else:
        # Default: save to output/{domain}.txt
        filename = f"output/{domain}.txt"
    
    # Remove existing file if it exists
    if os.path.exists(filename):
        os.remove(filename)

    # Create output directory if it doesn't exist
    if not os.path.exists(os.path.dirname(filename)):
        try:
            os.makedirs(os.path.dirname(filename))
        except OSError as exc: 
            # Ignore "directory already exists" errors
            if exc.errno != errno.EEXIST:
                raise
    
    # Write each URL to file (one per line)
    for i in final_urls:
        with open(filename, "a", encoding="utf-8") as f:
            f.write(i + "\n")