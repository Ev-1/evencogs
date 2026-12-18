from .dailycriminal import DailyCriminal


async def setup(bot):
    cog = DailyCriminal(bot)
    await cog.initialize()
    await bot.add_cog(cog)