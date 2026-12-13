
import asyncio

from database.connection import create_tasks_table, DB_PATH


async def main():
    await create_tasks_table()

    print("Database created successfully!")
    print("Database location:", DB_PATH)


if __name__ == "__main__":
    asyncio.run(main())
