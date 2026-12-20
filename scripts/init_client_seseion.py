from contextlib import asynccontextmanager
from telethon import TelegramClient
from telethon.sessions import StringSession
from dotenv import load_dotenv
import aiofiles
import json
import os


load_dotenv()


async def _init ( phone ):

    async with aiofiles.open( "/home/worker/db.json", 'r', encoding='utf-8') as f:
        db = json.loads( await f.read() )


    if not db[ str( phone ) ][ "is_live" ]:
        raise OSError(f"db[{phone}]['is_live'] -> false")

    session  = StringSession( db[ str( phone ) ][ "string_sessions" ][ "main" ] )
    api_id   = os.getenv("API_ID")
    api_hash = os.getenv("API_HASH")

    ac = TelegramClient( session, api_id, api_hash )

    try:
        await ac.connect()
        if (await ac.get_me()) is None:
            raise TypeError( f"client({phone}).get_me() is None")

    except Exception as e:
        raise e

    else:
        return ac



@asynccontextmanager
async def context_client ( phone ):
    ac = await _init ( phone )
    try:
        yield ac

    finally:
        if ac.is_connected():
            await ac.disconnect()


async def get_client ( phone ):
    return await _init ( phone )
