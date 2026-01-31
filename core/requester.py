import requests
import random
import time
from typing import Tuple


def connector(url: str) -> Tuple[bool | str, bool]:
    """
    Make HTTP request to archive URL and handle retries.
    
    Args:
        url: The URL to request
    
    Returns:
        Tuple of (response_text or False, should_retry)
    """
    result = False    # List of common user agents for rotating requests    user_agent_list = [
   #Chrome
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/60.0.3112.113 Safari/537.36',
    'Mozilla/5.0 (Windows NT 6.1; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/60.0.3112.90 Safari/537.36',
    'Mozilla/5.0 (Windows NT 5.1; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/60.0.3112.90 Safari/537.36',
    'Mozilla/5.0 (Windows NT 6.2; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/60.0.3112.90 Safari/537.36',
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/44.0.2403.157 Safari/537.36',
    'Mozilla/5.0 (Windows NT 6.3; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/60.0.3112.113 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/57.0.2987.133 Safari/537.36',
    'Mozilla/5.0 (Windows NT 6.1; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/57.0.2987.133 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/55.0.2883.87 Safari/537.36',
    'Mozilla/5.0 (Windows NT 6.1; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/55.0.2883.87 Safari/537.36',
    #Firefox
    'Mozilla/4.0 (compatible; MSIE 9.0; Windows NT 6.1)',
    'Mozilla/5.0 (Windows NT 6.1; WOW64; Trident/7.0; rv:11.0) like Gecko',
    'Mozilla/5.0 (compatible; MSIE 9.0; Windows NT 6.1; WOW64; Trident/5.0)',
    'Mozilla/5.0 (Windows NT 6.1; Trident/7.0; rv:11.0) like Gecko',
    'Mozilla/5.0 (Windows NT 6.2; WOW64; Trident/7.0; rv:11.0) like Gecko',
    'Mozilla/5.0 (Windows NT 10.0; WOW64; Trident/7.0; rv:11.0) like Gecko',
    'Mozilla/5.0 (compatible; MSIE 9.0; Windows NT 6.0; Trident/5.0)',
    'Mozilla/5.0 (Windows NT 6.3; WOW64; Trident/7.0; rv:11.0) like Gecko',
    'Mozilla/5.0 (compatible; MSIE 9.0; Windows NT 6.1; Trident/5.0)',
    'Mozilla/5.0 (Windows NT 6.1; Win64; x64; Trident/7.0; rv:11.0) like Gecko',
    'Mozilla/5.0 (compatible; MSIE 10.0; Windows NT 6.1; WOW64; Trident/6.0)',
    'Mozilla/5.0 (compatible; MSIE 10.0; Windows NT 6.1; Trident/6.0)',
    'Mozilla/4.0 (compatible; MSIE 8.0; Windows NT 5.1; Trident/4.0; .NET CLR 2.0.50727; .NET CLR 3.0.4506.2152; .NET CLR 3.5.30729)'
]
    # Randomly select a user agent to avoid detection
    user_agent = random.choice(user_agent_list)
    # Set request headers with random user agent
    headers = {'User-Agent': user_agent}
 
    try:
        # TODO control request headers in here
        # Make GET request with timeout to Wayback Machine
        response = requests.get(url, headers=headers, timeout=30)
        result = response.text
        retry = False
        # Raise exception for HTTP error status codes
        response.raise_for_status()
    except requests.exceptions.ConnectionError as e:
        # Handle connection errors (network issues)
        retry = False
        print("\u001b[31;1mCan not connect to server. Check your internet connection.\u001b[0m")
    except requests.exceptions.Timeout as e:
        # Handle timeout errors - retry with delay
        retry = True
        print("\u001b[31;1mOOPS!! Timeout Error. Retrying in 2 seconds.\u001b[0m")
        time.sleep(2)
    except requests.exceptions.HTTPError as err:
        # Handle HTTP errors (4xx, 5xx) - retry with delay
        retry = True
        print(f"\u001b[31;1m {err}. Retrying in 2 seconds.\u001b[0m")
        time.sleep(2)
    except requests.exceptions.RequestException as e:
        # Handle other request errors
        retry = True
        print(f"\u001b[31;1m {e} Can not get target information\u001b[0m")
        print("\u001b[31;1mIf you think this is a bug or unintentional behaviour. Report here : https://github.com/0xKayala/ParamSpider/issues\u001b[0m")
    except KeyboardInterrupt as k:
        # Handle user interruption (Ctrl+C)
        retry = False
        print("\u001b[31;1mInterrupted by user\u001b[0m")
        raise SystemExit(k)
    finally:
        # Always return the result and retry status
