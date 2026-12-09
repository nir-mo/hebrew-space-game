"""Regenerate the game's voice clips: .venv/bin/python gen_sounds.py"""
import asyncio
import pathlib

import edge_tts

VOICE = "he-IL-HilaNeural"
RATE = "-15%"  # slightly slower for a 4-year-old

LETTERS = ["אָלֶף","בֵּית","גִּימֶל","דָּלֶת","הֵא","וָו","זַיִן","חֵית","טֵית","יוֹד","כָּף",
           "לָמֶד","מֵם","נוּן","סָמֶךְ","עַיִן","פֵּא","צָדִי","קוֹף","רֵישׁ","שִׁין","תָּו"]

phrases = {}
for i, name in enumerate(LETTERS):
    phrases[f"p{i}"] = f"אֵיפֹה הָאוֹת {name}?"
    phrases[f"t{i}"] = f"זֹאת הָאוֹת {name}."
for j, txt in enumerate(["כָּל הַכָּבוֹד!", "מְעוּלֶה!", "אֵיזֶה יוֹפִי!", "נָכוֹן מְאוֹד!"]):
    phrases[f"praise{j}"] = txt
phrases["win"] = "כָּל הַכָּבוֹד! נִצַּחְתְּ!"
phrases["sticker"] = "זָכִית בְּמַדְבֵּקָה חֲדָשָׁה!"
phrases["go"] = "יוֹצְאִים לֶחָלָל!"


async def main():
    out = pathlib.Path(__file__).parent / "sounds"
    out.mkdir(exist_ok=True)
    for key, text in phrases.items():
        await edge_tts.Communicate(text, VOICE, rate=RATE).save(str(out / f"{key}.mp3"))
        print(key, text)


asyncio.run(main())
