import asyncio

async def download_file(file_name):
    print(f"Downloading :{file_name}")
    await asyncio.sleep(3)
    print(f"{file_name}: downloaded")
    
async def main():
    await asyncio.gather(
        download_file("abc"),
        download_file("xyz"),
        download_file("pqr")
    )


asyncio.run(main())
    
    