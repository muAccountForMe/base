#!/home/worker/venv/bin/python3
import sys
import asyncio
import modulefinder
from moduls.get_code import get_code
if __name__ == "__main__":print( asyncio.run( get_code( sys.argv[1] ) ) )
