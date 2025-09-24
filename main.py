from dotenv import load_dotenv
import os
import importlib

# ----------------------------------------------------------------------------------------------------------------------
#
# MAIN - To be used for tests only!
#
# ----------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":

    # Load the .env file
    load_dotenv()

    phone_number = os.getenv("PHONE_NUMBER")
    puk = os.getenv("PUK")
    
    from custom_components.wind3.wind3 import Wind3

    Wind3Obj = Wind3(params={
        'phone_number': phone_number,
        'puk': puk
    })
    import asyncio
    asyncio.run(Wind3Obj.fetch_data())

    #import time
    #time.sleep(5)
    #asyncio.run(Wind3Obj.fetch_data())





