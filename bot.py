import discord
import os
from dotenv import load_dotenv
from scorer import score

load_dotenv()  # .envファイルを読み込む
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"{client.user} が起動したで！")

@client.event
async def on_message(message):
    # 自分自身のメッセージは無視
    if message.author == client.user:
        return
    
    # 川柳検出ボットのメッセージか確認
    if message.author.bot and "川柳を検出しました" in message.content:
        # 「」の中身を取り出す
        import re
        match = re.search(r'「(.+)」', message.content)
        if not match:
            return
        
        # 半角スペースで3つに分割
        parts = match.group(1).split(" ")
        if len(parts) != 3:
            return
        
        ku1, ku2, ku3 = parts
        point, season, comment = score(ku1, ku2, ku3)
        
        # 季節の絵文字
        season_emoji = {
            "春": "🌸", "夏": "🌊", "秋": "🍂", "冬": "❄️"
        }
        emoji = season_emoji.get(season, "📝")
        
        # 返信メッセージを組み立てる
        reply = f"{emoji}「{ku1} {ku2} {ku3}」\n"
        reply += f"**{point}点**\n"
        reply += f"{comment}"
        
        await message.channel.send(reply)

client.run(TOKEN)