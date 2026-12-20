from Mmoduls.init_client_seseion import *
import asyncio
import sys
import re

async def get_code ( phone ):
  async with context_client ( phone ) as ac:
    mess = await ac.get_messages ( 777000, limit = 1)
    if mess and mess[0].text and ( match := re.search ( r'(\d{5,6})', mess[0].text) ):
      md = mess[0].date
      return { f"{md.month}.{md.day} {md.hour}:{md.minute}:{md.second}" : f"{match.group(1):^9}" }
    else: "NOT FOUND CODE"



