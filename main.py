import discord
from discord.ext import commands
from discord.ui import Button, View

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# Puzzles with clean image generation URLs
PUZZLES = [
    {
        "fen": "r1bqkb1r/pppp1ppp/2n2n2/4p3/2B1P3/5Q2/PPPP1PPP/RNB1K1NR_w_KQkq_-_4_4",
        "description": "🧩 **White to move.** Black forgot to defend their f7 pawn! What is the fastest checkmate?",
        "choices": ["Nf3 (Develop)", "Qxf7# (Scholar's Mate!)", "Bxf7+ (Check)", "d4 (Attack center)"],
        "correct": "Qxf7# (Scholar's Mate!)",
        "reply_correct": "👑 **BOOM! Scholar's Mate!** Game over, you won!",
        "reply_wrong": "❌ **Missed it!** You had a 1-move checkmate right there on f7!"
    },
    {
        "fen": "R7/5p1k/5Ppp/8/8/1q6/6PP/6RK_w_-_-_0_1",
        "description": "🧩 **White to move and force checkmate in 2!** What is the winning move?",
        "choices": ["Ra7 (Attack)", "Qf8 (Threaten mate)", "Qb1 (Defend)", "Rh8+ (Rook Sacrifice!)"],
        "correct": "Rh8+ (Rook Sacrifice!)",
        "reply_correct": "🚀 **CORRECT!** After Rh8+ Kxh8, Qh6+ and Qg7# is a beautiful forced checkmate!",
        "reply_wrong": "❌ **Wrong move!** That gives Black time to defend or checkmate you instead."
    }
]

class PuzzleView(View):
    def __init__(self, puzzle, embed):
        super().__init__(timeout=60)
        self.puzzle = puzzle
        self.embed = embed

        for choice in puzzle["choices"]:
            button = Button(label=choice, style=discord.ButtonStyle.primary)
            button.callback = self.make_callback(choice)
            self.add_item(button)

    def make_callback(self, choice_label):
        async def callback(interaction: discord.Interaction):
            for item in self.children:
                item.disabled = True
            
            if choice_label == self.puzzle["correct"]:
                self.embed.description = f"{self.puzzle['description']}\n\n{self.puzzle['reply_correct']}"
                # Turn embed border green for correct answer
                self.embed.color = discord.Color.green() 
            else:
                self.embed.description = f"{self.puzzle['description']}\n\n{self.puzzle['reply_wrong']}\nThe correct answer was: **{self.puzzle['correct']}**"
                # Turn embed border red for wrong answer
                self.embed.color = discord.Color.red()
                
            await interaction.response.edit_message(embed=self.embed, view=self)
        return callback

@bot.event
async def on_ready():
    print(f"🎉 Success! {bot.user.name} Chess Image Bot is ONLINE!")

@bot.command()
async def puzzle(ctx):
    import random
    selected_puzzle = random.choice(PUZZLES)
    
    # Create a gorgeous Discord Embed box
    embed = discord.Embed(
        title="⚔️ Chess Tactical Puzzle ⚔️",
        description=selected_puzzle["description"],
        color=discord.Color.blue()
    )
    
    # This automatically converts the chess data into a real clear image!
    image_url = f"https://lichess1.org/export/fen.gif?fen={selected_puzzle['fen']}&theme=brown&piece=cburnett"
    embed.set_image(url=image_url)
    
    view = PuzzleView(selected_puzzle, embed)
    await ctx.send(embed=embed, view=view)

# PASTE YOUR SECRET TOKEN INSIDE THE QUOTES BELOW!
bot.run("YOUR_TOKEN_HERE") this is my code