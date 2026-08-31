import os
import json
import sys
from typing import List, Optional


def save_func(final_urls: List[str], outfile: Optional[str], domain: str, as_json: bool = False) -> None:
    """
    Save extracted URLs to a file.
    
    Args:
        final_urls: List of URLs to save
        outfile: Output filename (optional, defaults to output/{domain}.txt)
        domain: Domain name (used for default output filename)
        as_json: If True, write JSON format instead of plain text
    """
    if outfile:
        filename = outfile if "/" in outfile else f'output/{outfile}'
    else:
        ext = ".json" if as_json else ".txt"
        filename = f"output/{domain}{ext}"

    dirpath = os.path.dirname(filename)
    if dirpath:
        os.makedirs(dirpath, exist_ok=True)

    with open(filename, "w", encoding="utf-8") as f:
        if as_json:
            json.dump({"domain": domain, "parameters": final_urls, "count": len(final_urls)}, f, indent=2)
            f.write("\n")
        else:
            f.write("\n".join(final_urls) + "\n")


def print_json(final_urls: List[str], domain: str) -> None:
    """Write JSON to stdout."""
    json.dump({"domain": domain, "parameters": final_urls, "count": len(final_urls)}, sys.stdout, indent=2)
    sys.stdout.write("\n")
