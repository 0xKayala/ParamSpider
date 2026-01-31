import warnings
warnings.filterwarnings("ignore", category=SyntaxWarning)

import re
from typing import List, Optional


def param_extract(response: str, level: Optional[str], black_list: List[str], placeholder: str) -> List[str]:
    """ 
    Function to extract URLs with parameters (ignoring the black list extension)
    
    Args:
        response: The response text containing URLs
        level: Level of extraction ('high' for nested parameters, None for basic)
        black_list: List of extensions to exclude (e.g., ['.php', '.js'])
        placeholder: String to append after parameter names (default 'FUZZ')
    
    Returns:
        List of unique extracted parameters
    """
    
    # Regex pattern to find URLs with query parameters
    # Pattern breakdown: 
    #   .*? - any characters (non-greedy)
    #   :\/\/ - protocol separator (http:// or https://)
    #   .* - host and path
    #   \? - query string indicator
    #   .* - query parameters
    #   = - parameter assignment
    #   [^$] - any character except end of string
    parsed = list(set(re.findall(r'.*?:\/\/.*\?.*=[^$]', response)))
    final_uris = []
    
    # Process each found URL
    for i in parsed:
        # Find position of first '=' (parameter assignment)
        delim = i.find('=')
        # Find position of second '=' if it exists (nested parameter)
        second_delim = i.find('=', i.find('=') + 1)
        
        # Check if URL should be excluded based on file extension
        if len(black_list) > 0:
            # Create regex pattern from black_list extensions
            words_re = re.compile("|".join(black_list))
            if not words_re.search(i):
                # URL doesn't match any excluded extension - add it
                final_uris.append((i[:delim+1] + placeholder))
                # For high level, also extract nested parameters
                if level == 'high':
                    final_uris.append(i[:second_delim+1] + placeholder)
        else:
            # No exclusions - add all parameters
            final_uris.append((i[:delim+1] + placeholder))
            # For high level, also extract nested parameters
            if level == 'high':
                final_uris.append(i[:second_delim+1] + placeholder)

    # Return unique URLs only (remove duplicates)
    return list(set(final_uris))
