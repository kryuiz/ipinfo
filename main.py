#!/usr/bin/env python3

"""
ipinfo - Simple IP/Domain fetcher CLI tool
Author: kryuiz (c) 2026
License: MIT

Note: Uses ip-api.com. Non-commercial use only.
"""

from urllib.request import urlopen
from json import loads, dumps
from argparse import ArgumentParser

url = 'http://ip-api.com/json/'


parser = ArgumentParser(description='Get geolocation info for ip or domain')
parser.add_argument('target', nargs='?', help='IP adress or domain for lookup')
parser.add_argument('-v', '--verbose', action='store_true', help='Show detailed output')
parser.add_argument('-o', '--output', help='Save output to a JSON file')
parser.add_argument('-V', '--version', action='version', version='ipinfo 1.0.0')

args = parser.parse_args()


if args.target:
    url += args.target


if not args.verbose:
    url += '?fields=58331'
else:
    url += '?fields=66846719'

response = urlopen(url)
data = loads(response.read().decode('utf-8'))


if data['status'] == 'success':
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as file:
            json_string = dumps(data, ensure_ascii=False, indent=2)
            file.write(json_string)

        print(f'JSON data saved in {args.output}')

    else:
        if args.verbose:
            print(dumps(data, indent=2))

        else:
            print(
f'''Country(Country Code): {data['country']}({data['countryCode']})
Region(City): {data['regionName']}({data['city']})
Latitude, Longitude: {data['lat']}, {data['lon']}
Timezone: {data['timezone']}
ISP name: {data['isp']}
IP used for the query: {data['query']}''')

else:
    print(f"ERROR: {data['message']}")

