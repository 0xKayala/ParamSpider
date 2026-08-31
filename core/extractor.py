import warnings
warnings.filterwarnings("ignore", category=SyntaxWarning)

import re
from typing import List, Optional


def param_extract(response: str, level: Optional[str], black_list: List[str], placeholder: str) -> List[str]:
    """
    Function to extract URLs with parameters (ignoring the black list extension).
    
    Args:
        response: The response text containing URLs
        level: Level of extraction ('high' for nested parameters, None for basic)
        black_list: List of extensions to exclude (e.g., ['.php', '.js'])
        placeholder: String to append after parameter names (default 'FUZZ')
    
    Returns:
        List of unique extracted parameters
    """
    parsed = list(set(re.findall(r'.*?:\/\/.*\?.*=[^$]', response)))
    final_uris = []

    # ponytail: compile once, not per-URL
    words_re = re.compile("|".join(black_list)) if black_list else None

    for url in parsed:
        delim = url.find('=')
        second_delim = url.find('=', delim + 1)

        # Skip URLs that match excluded extensions
        if words_re and words_re.search(url):
            continue

        final_uris.append(url[:delim + 1] + placeholder)

        if level == 'high' and second_delim != -1:
            final_uris.append(url[:second_delim + 1] + placeholder)

    return list(set(final_uris))
