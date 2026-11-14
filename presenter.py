from pathlib import Path
from PIL import Image, ImageDraw
from gtts import gTTS
import subprocess
import sys

BASE = Path.home() / "sureya_ai"
OUT = BASE / "exports"
OUT.mkdir(parents=True, exist_ok=True)

print("================================")
print(" SUREYA GLOBAL AI PRESENTER")
print(" YOUTUBE MONETIZATION TRAINING")
print("================================")

training = """
እንኳን ወደ ሱሬያ ግሎባል በደህና መጡ።
ዛሬ ስለ YouTube Monetization ወይም ከዩቲዩብ ገቢ ማግኘት ሙሉ ስልጠና እናቀርባለን።

ክፍል አንድ። የYouTube Partner Program መስፈርቶች።

ዩቲዩብ የአጋርነት ፕሮግራም ሁለት ዋና ደረጃዎች አሉት።
የመጀመሪያው ደረጃ በተፈቀዱ አገራት ለFan Funding እና ለተወሰኑ የገቢ ባህሪያት የሚያበቃ ነው።
ይህም 500 Subscribers፣ ባለፉት 90 ቀናት ውስጥ ሶስት Public Videos፣ እና ባለፉት 12 ወራት 3000 የህዝብ የረጅም ቪዲዮ የWatch Hours ወይም ባለፉት 90 ቀናት 3 ሚሊዮን ትክክለኛ የShorts እይታዎች ይፈልጋል።

ሁለተኛው ደረጃ ሙሉ የማስታወቂያ ገቢ ለማግኘት ነው።
1000 Subscribers እና ባለፉት 12 ወራት 4000 የህዝብ የረጅም ቪዲዮ የWatch Hours ወይም ባለፉት 90 ቀናት 10 ሚሊዮን ትክክለኛ የShorts እይታዎች ያስፈልጋሉ።
የShorts እይታዎች የ4000 የWatch Hours መስፈርትን አይተኩም።
የአገር ብቁነትን በYouTube Studio የEarn ገጽ ላይ ያረጋግጡ።

ክፍል ሁለት። ዋና ዋና ቅድመ ሁኔታዎች።

የYouTube Monetization Policies እና የCopyright ህጎችን ማክበር አለብዎት።
በGoogle Account ላይ 2-Step Verification ማብራት ያስፈልጋል።
በቻናሉ ላይ ንቁ Community Guidelines Strike መኖር የለበትም።
እንዲሁም የAdSense for YouTube መለያ ማያያዝ ያስፈልጋል።
ከ18 ዓመት በታች ለሆኑ ፈጣሪዎች የክፍያ መለያ ጉዳይ በወላጅ ወይም በህጋዊ አሳዳጊ እርዳታ መፈጸም ይኖርበታል።

ክፍል ሶስት። የገቢ ምንጮች።

Watch Page Ads በረጅም ቪዲዮዎች ላይ ከሚታዩ ማስታወቂያዎች ገቢ ያስገኛል።
Shorts Feed Ads በShorts መካከል ከሚታዩ ማስታወቂያዎች ገቢ ያስገኛል።
Super Chat እና Super Thanks ተመልካቾች በሚደግፉበት መንገድ ናቸው።
Channel Memberships ደግሞ ተመልካቾች በየወሩ ክፍያ እየከፈሉ የቻናሉ አባል የሚሆኑበት አገልግሎት ነው።
እነዚህ ባህሪያት በሁሉም አገር እና ቻናል ላይ አይገኙም።

ክፍል አራት። የማመልከቻ ሂደት።

መጀመሪያ YouTube Studio ይክፈቱ።
ከዚያ Earn የሚለውን ይጫኑ።
የSubscribers እና Watch Hours ሁኔታዎን ይመልከቱ።
ብቁ ሲሆኑ Apply Now የሚለው ይታያል።
የYouTube ውሎችን ያንብቡና ይቀበሉ።
ከዚያ AdSense for YouTube ያያይዙ።
በመጨረሻ YouTube ቻናልዎን ይገመግማል።
ማመልከቻ ማስገባት ብቻ የገቢ ፈቃድ አያረጋግጥም።

ክፍል አምስት። ቻናልን ለማሳደግ አምስት ስትራቴጂዎች።

አንደኛ። በተወሰነ የይዘት ርዕስ ላይ ያተኩሩ።
ሁለተኛ። የቪዲዮዎን መጀመሪያ ሰከንዶች ተመልካቹን የሚስቡ ያድርጉ።
ሶስተኛ። Shorts እና ረጅም ቪዲዮዎችን በአንድነት ይጠቀሙ።
አራተኛ። በቋሚ ፕሮግራም ቪዲዮ ያውጡ።
አምስተኛ። የሌሎችን ቪዲዮ ወይም ሙዚቃ ያለፈቃድ አትጠቀሙ።
የራስዎን የተለየ ሀሳብ፣ ድምፅ እና አቀራረብ ይጠቀሙ።

የመጨረሻ መልዕክት።

የYouTube ስኬት በአንድ ቀን አይመጣም።
ጥራት፣ ትዕግስት፣ ተከታታይነት እና ከተመልካቾች ጋር ጥሩ ግንኙነት ያስፈልጋሉ።
ይህ ስልጠና በሱሬያ ግሎባል ቀርቦላችኋል።
ለተጨማሪ ትምህርቶች ቻናሉን Subscribe ያድርጉ።
እናመሰግናለን።
"""

print("Amharic voice is being generated...")
try:
    audio = BASE / "monetization_training.mp3"
    gTTS(text=training, lang="am", slow=False).save(str(audio))
except Exception as e:
    print("Voice generation failed:", e)
    print("Check internet connection and try again.")
    sys.exit(1)

print("Creating SUREYA GLOBAL video background...")
img = Image.new("RGB", (720, 1280), (8, 20, 75))
draw = ImageDraw.Draw(img)

draw.rectangle((22, 22, 698, 1258), outline=(235, 190, 65), width=5)
draw.rectangle((55, 280, 665, 920), outline=(235, 190, 65), width=3)

draw.text((360, 390), "SUREYA GLOBAL", fill="white", anchor="mm")
draw.text((360, 510), "YOUTUBE", fill=(245, 200, 75), anchor="mm")
draw.text((360, 590), "MONETIZATION", fill="white", anchor="mm")
draw.text((360, 670), "COMPLETE TRAINING", fill=(245, 200, 75), anchor="mm")
draw.text((360, 1050), "LEARN • CREATE • GROW", fill="white", anchor="mm")

bg = BASE / "training_background.png"
img.save(bg)

video = OUT / "SUREYA_GLOBAL_MONETIZATION_TRAINING.mp4"

print("Rendering video...")
cmd = [
    "ffmpeg", "-y",
    "-loop", "1",
    "-framerate", "25",
    "-i", str(bg),
    "-i", str(audio),
    "-c:v", "libx264",
    "-preset", "ultrafast",
    "-tune", "stillimage",
    "-c:a", "aac",
    "-b:a", "128k",
    "-pix_fmt", "yuv420p",
    "-shortest",
    "-movflags", "+faststart",
    str(video)
]

try:
    subprocess.run(cmd, check=True)
except Exception as e:
    print("Video rendering failed:", e)
    sys.exit(1)

print("\n================================")
print("VIDEO CREATED SUCCESSFULLY")
print(video)
print("================================")
