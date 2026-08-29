from typing import Final
import os
from dotenv import load_dotenv
from discord import Intents, Client, Message
from responses import get_response

load_dotenv()
TOKEN: Final[str] = os.getenv('DISCORD_TOKEN')

# Setup intents and client using lowercase variable names
intents: Intents = Intents.default()
intents.message_content = True
client: Client = Client(intents=intents)

async def send_message(message: Message, user_message: str) -> None:
    if not user_message:
        print("nothing ;-;")
        return

    is_private = user_message[0] == '?'

    if is_private:
        user_message = user_message[1:]
    try:
        response: str = get_response(user_message)
        # Parentheses ensure the result of either branch gets awaited properly
        await (message.author.send(response) if is_private else message.channel.send(response))
    except Exception as e:
        print(e)

@client.event
async def on_ready() -> None:
    print(f'{client.user} is here')

@client.event
async def on_message(message: Message) -> None:
    if message.author == client.user:
        return

    username: str = str(message.author)
    user_message: str = message.content
    channel: str = str(message.channel)

    print(f'[{channel}] {username}: "{user_message}"')
    await send_message(message, user_message)

def main() -> None:
    client.run(TOKEN)

if __name__ == '__main__':
    main()
