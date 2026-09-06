#!/usr/bin/env python3
"""
ParamSpider - Parameter miner for humans
A parameter discovery tool using web archives.
"""

from core import requester, extractor, save_it
from urllib.parse import unquote
from typing import List, Optional
import re
import argparse
import os
import sys
import time

__version__ = "1.1.0"

start_time = time.time()


def validate_domain(domain: str) -> bool:
    domain_regex = r'^[a-zA-Z0-9]([a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(\.[a-zA-Z0-9]([a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$'
    return re.match(domain_regex, domain) is not None


def main() -> None:
    banner = r"""\u001b[36m
            ___                               _    __       
           / _ \___ ________ ___ _  ___ ___  (_)__/ /__ ____
          / ___/ _ `/ __/ _ `/  ' \(_-</ _ \/ / _  / -_) __/
         /_/   \_,_/_/  \_,_/_/_/_/___/ .__/_/\_,_/\__/_/   
                                     /_/                    
                               
                               - coded with <3 by Devansh Batham 
       \u001b[0m
    """
    print(banner)

    parser = argparse.ArgumentParser(description='ParamSpider a parameter discovery suite')
    parser.add_argument('-d', '--domain', help='Domain name of the target [ex: hackerone.com]', required=True)
    parser.add_argument('-s', '--subs', help='Include subdomains [ex: --subs false]', default='true')
    parser.add_argument('-l', '--level', help='For nested parameters [ex: --level high]')
    parser.add_argument('-e', '--exclude', help='Extensions to exclude [ex: --exclude php,aspx]')
    parser.add_argument('-o', '--output', help='Output file name [by default: domain.txt]')
    parser.add_argument('-p', '--placeholder', help='Placeholder string after parameter name', default='FUZZ')
    parser.add_argument('-q', '--quiet', help='Suppress console output', action='store_true')
    parser.add_argument('-r', '--retries', help='Number of retries for errors', default=3, type=int)
    parser.add_argument('--json', dest='as_json', help='Output in JSON format', action='store_true')
    parser.add_argument('--stdout', dest='to_stdout', help='Print results to stdout only (no file)', action='store_true')
    parser.add_argument('--version', action='version', version=f'paramspider {__version__}')
    args = parser.parse_args()

    if not validate_domain(args.domain):
        print(f"\u001b[31;1m[ERROR] Invalid domain format: {args.domain}\u001b[0m")
        sys.exit(1)

    if args.subs.lower() == 'true':
        url = f"https://web.archive.org/cdx/search/cdx?url=*.{args.domain}/*&output=txt&fl=original&collapse=urlkey&page=/"
    else:
        url = f"https://web.archive.org/cdx/search/cdx?url={args.domain}/*&output=txt&fl=original&collapse=urlkey&page=/"

    print(f"\u001b[36m[*] Fetching URLs for {args.domain}...\u001b[0m")

    response = False
    retry = True
    retries = 0

    try:
        while retry and retries <= args.retries:
            response, retry = requester.connector(url)
            retries += 1
    except ValueError:
        print(f"\u001b[31;1m[ERROR] Invalid retry count: {args.retries}. Must be a number.\u001b[0m")
        sys.exit(1)

    if response is False:
        print("\u001b[31;1m[ERROR] Failed to retrieve data from web archive.\u001b[0m")
        return

    response = unquote(response)

    black_list = []
    if args.exclude:
        if "," in args.exclude:
            black_list = ["." + ext for ext in args.exclude.split(",")]
        else:
            black_list.append("." + args.exclude)
        print(f"\u001b[31m[!] URLs containing these extensions will be excluded: {black_list}\u001b[0m\n")

    print(f"\u001b[36m[*] Extracting parameters...\u001b[0m")
    final_uris = extractor.param_extract(response, args.level, black_list, args.placeholder)

    if not final_uris:
        print("\u001b[33;1m[!] No parameters found for this domain.\u001b[0m")
        return

    if args.to_stdout:
        if args.as_json:
            save_it.print_json(final_uris, args.domain)
        else:
            print('\n'.join(final_uris))
        return

    try:
        save_it.save_func(final_uris, args.output, args.domain, as_json=args.as_json)
    except IOError as e:
        print(f"\u001b[31;1m[ERROR] Failed to save output file: {e}\u001b[0m")
        sys.exit(1)

    if not args.quiet:
        print("\u001b[32;1m")
        print('\n'.join(final_uris))
        print("\u001b[0m")

    elapsed = round(time.time() - start_time, 2)
    print(f"\n\u001b[32m[+] Total retries: {retries - 1}\u001b[0m")
    print(f"\u001b[32m[+] Unique parameters found: {len(final_uris)}\u001b[0m")
    if not args.to_stdout:
        output_path = args.output if args.output and "/" in args.output else f"output/{args.output or args.domain + ('.json' if args.as_json else '.txt')}"
        print(f"\u001b[32m[+] Output saved to: \u001b[36m{output_path}\u001b[0m")
    print(f"\u001b[32m[+] Execution time: {elapsed}s\u001b[0m")


if __name__ == "__main__":
    main()
