

import motor.motor_asyncio

from config import MONGO_DB_URI

# MongoDB Connection
mongo_client = motor.motor_asyncio.AsyncIOMotorClient(
    MONGO_DB_URI
)

db = mongo_client["MusicBot"]

# Collections
usersdb = db["users"]
chatsdb = db["chats"]
sudoersdb = db["sudoers"]


# Add User
async def add_user(user_id: int):
    await usersdb.update_one(
        {"_id": user_id},
        {"$set": {"user_id": user_id}},
        upsert=True
    )


# Get Users
async def get_users():
    users = []
    async for user in usersdb.find():
        users.append(user)
    return users


# Remove User
async def remove_user(user_id: int):
    await usersdb.delete_one({"_id": user_id})


# Add Chat
async def add_chat(chat_id: int):
    await chatsdb.update_one(
        {"_id": chat_id},
        {"$set": {"chat_id": chat_id}},
        upsert=True
    )


# Get Chats
async def get_chats():
    chats = []
    async for chat in chatsdb.find():
        chats.append(chat)
    return chats


# Remove Chat
async def remove_chat(chat_id: int):
    await chatsdb.delete_one({"_id": chat_id})


# Check MongoDB Connection
async def ping_db():
    try:
        await mongo_client.admin.command("ping")
        return True
    except Exception:
        return False
