# import asyncio
# import httpx

# async def fetch_data(url):
#     async with httpx.AsyncClient() as client:
#         response = await client.get(url)
#         print("Status:", response.status_code)
#         print(response.json())

# async def main():
#     await fetch_data("https://jsonplaceholder.typicode.com/posts/1")

# asyncio.run(main())



# import asyncio
# import httpx

# async def fetch_data(client, post_id):
#     url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

#     response = await client.get(url)
#     response.raise_for_status()

#     data = response.json()

#     print(f"\nPost ID: {data['id']}")
#     print(f"Title: {data['title']}")

# async def main():
#     async with httpx.AsyncClient() as client:

#         await asyncio.gather(
#             fetch_data(client, 1),
#             fetch_data(client, 2),
#             fetch_data(client, 3)
#         )

# asyncio.run(main())



import asyncio
import httpx

async def fetch_data(client, post_id):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

    try:
        response = await client.get(url)
        response.raise_for_status()

        data = response.json()

        print(f"Post {post_id}: {data['title']}")

    except httpx.TimeoutException:
        print(f"Post {post_id}: Request timed out")

    except httpx.HTTPStatusError as e:
        print(f"Post {post_id}: HTTP error {e.response.status_code}")

    except httpx.RequestError as e:
        print(f"Post {post_id}: Network error - {e}")
        
    finally:
        print(f"Finished processing post {post_id}")

async def main():
    async with httpx.AsyncClient(timeout=5.0) as client:
        await asyncio.gather(
            fetch_data(client, 1),
            fetch_data(client, 999999),
            fetch_data(client, 2)
        )

asyncio.run(main())