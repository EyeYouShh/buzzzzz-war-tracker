import json, re, os
from datetime import datetime, timedelta

# ===== ACTIVE MEMBERS (current roster) =====
ACTIVE = {
    # Auto-updated 1/2/27 — 44 members
    "#AgentKush007","*iaN*","-13lackHawk-","Aye","BEAST","Big Steppa","Chestnut","Clasher JD","Cole","DE1","Dubnation","F16","FIGHTER","Jac","Kizaru","Marrow","Mason","Mr.Joshi","Ollie","Pam from HR","Printemps","Ryan.","SWAG-YOLO","SWAGMUFFIN90","Slime","St.Markus","Ste","SurgeGold","THÒR","Tupac","William","arius67'","crimpo","gen","hole","jash","josh","jukes\md","mothgilf1","perfectguy10104","roham","stage6yo","studkiller","tiger king"
}

# ===== PLAYER TH LEVELS (from ClashSpot, in ClashSpot display order) =====
# Order = ClashSpot trophy/league rank within each TH tier — used as default sort
PLAYER_TH = {
    "Slayer": 18,
    "gen": 19, "Gr8Conqueror": 17,
    "stage6yo": 18, "wato": 16, "drybonez": 16,
    "Americanpatriot": 16, "Big Steppa": 18, "SwiftyKinja": 18, "stage5yo": 17, "DE1": 16,
    "crimpo": 17, "Cole": 16, "studkiller": 18, "rour": 14, "MiniPekka": 17,
    "Kizaru": 17, "Jac": 16, "Halid #1": 15, "SurgeGold": 18, "Loading…": 14,
    "Sumairu": 15, "Pam from HR": 15, "louis": 14, "imnotstraight10": 14,
    "the beast": 14, "seth": 14,
    "arius67'": 16, "Marrow": 17, "⚡️LSWreckless⚡️": 14, "Ste": 15, "uhlisuh": 13,
    "SWAGMUFFIN90": 15, "Brandon": 15, "Pharah": 13, "UNSTOPPABLE ADI": 14,
    "MR. ASURAN YT": 13, "jj": 13, "DandyPickle": 14, "F16": 15,
    "Stevie Wonder": 12, "das": 15, "rinz": 12,
    "Tretor": 13,
    "•KAILAN•": 19,
    "@INSTAGRAM": 16,
    "Vicious Viking": 18,
    "spawnofwar": 17,
    "خشم شب": 14,
    "amz": 14,
    "BSGxZion": 14,
    "hood": 14,
    "AHMAD KHAN": 14,
    "StopImAsianBro": 15,
    "Brodie": 17,
    "Kiromiga": 14,
    "Woot": 14,
    "filet minion": 14,
    "Aye": 15,
    "Amaan Ahmad": 14,
    "Good for you": 14,
    "SubZero": 16,
    "ZEROSUBS": 14,
    "swastik": 14,
    "My name is...": 14,
    "Beast Gamer": 14,
    "Tomahawk": 18,
    "roham": 17,
    "TigerGoMaow": 16,
    "Tupac": 18,
    "ʙᴜᴛᴄʜᴇʀ": 17,
    "♥امپراطور☆شمال♥": 17,
    "彡๛sulta彡": 17,
    "BARSA": 16,
    "BUILT DIFFERENT": 14,
    "SaYNaNaFoO": 18,
    "Slime": 18,
    "THE DARK SPY": 17,
    "Hoosierdaddy": 18,
    "The Black Pearl": 18,
    "Commando": 15,
    "wWwww": 15,
    "MAYKY": 16,
    "Mason": 18,
    "kk": 16,
    "ali": 15,
    "Jacob": 15,
    "up 2 no good": 16,
    "Let's fight": 16,
    "Anik the great": 17,
    "tiger king": 17,
    "Jaier_Kid": 16,
    "G.A": 17,
    "fishstick": 17,
    "JAAT": 16,
    "Larry": 18,
    "Pratham": 15,
    "ABHII": 15,
    "skylaaaa": 17,
    "RIPsj": 17,
    "mastermike": 15,
    "123456789101112": 15,
    "Mr.Joshi": 16,
    "ShUßh !!": 16,
    "Masum mahmud 02": 17,
    "Misu": 17,
    "masum mahmud": 17,
    "Masum mahmud 03": 17,
    "Descended": 14,
    "Lil Slime": 13,
    "Aye 9": 9,
    "Aye 2": 12,
    "donation bot DE": 13,
    "Aye 6": 10,
    "de4": 11,
    "Aye 3": 11,
    "Ghillie Reaper": 18,
    "Ghillie Glacier": 18,
    "TD,THOR": 15,
    "hridyansh": 16,
    "MR NîL ÖP": 15,
    "tinthanmg": 15,
    "Olive596": 11,
    "BigSmoke™": 16,
    "Erick": 17,
    "Hunter B": 17,
    "Buck": 16,
    "Aye 4": 11,
    "Aye 5": 11,
    "icyace": 13,
    "ritz": 15,
    "Aye 8": 10,
    "Aye 7": 10,
    "☠️DESTROYER☠️": 16,
    "Big_Johnson03": 15,
    "choiboi601": 17,
    "Ranger": 15,
    "jukes\md": 16,
    "BLUEJAYS™": 18,
    "hacker123": 18,
    "SWAG-YOLO": 19,
    "Robin2hood": 16,
    "cracker snacker": 19,
    "Dowletyar. 06": 15,
    "Rocky": 18,
    "eldude49": 16,
    "crispyscool": 15,
    "Clasher JD": 17,
    "#AgentKush007": 17,
    "perfectguy10104": 16,
    "Masterp;)": 19,
    "slogo": 15,
    "leo": 16,
    "〘✨ʍe̸H̸яz̶a̶d:〙": 15,
    "YASH": 16,
    "Dubnation": 17,
    "Llord_Iyke": 16,
    "*iaN*": 17,
    "wana": 16,
    "FIGHTER": 17,
    "-13lackHawk-": 14,
    "St.Markus": 17,
    "fL4mE": 15,
    "silent killer": 12,
    "NightCrawler": 14,
    "THÒR": 18,
    "Ashutosh": 18,
    "jash": 15,
    "Ryan.": 17,
    "BODYITTHEN!": 18,
    "wpb1224": 17,
    "pera": 16,
    "kingZ": 15,
    "SHADOW WARLORD": 16,
    "JLA": 18,
    "I don’t know": 15,
    "J2FRIED": 16,
    "aaron88": 18,
    "Ulisses Sr": 18,
    "QUANTUM.LORD": 16,
    "Sus Barney": 16,
    "quan": 11,
    "mothgilf1": 17,
    "Varl": 16,
    "josh": 17,
    "TimGod": 19,
    "king ruf ruf": 17,
    "mr.allan": 16,
    "zoheir1": 16,
    "Ollie": 16,
    "Kenoe": 16,
    "adran": 16,
    "Printemps": 19,
    "William": 18,
    "FrostosaurusRex": 17,
    "hole": 19,
    "Vein Rockstar": 19,
    "Chestnut": 18,
    "➡️R『O『B『I『N⬅️": 17,
    "BEAST": 17,
}
# In-game order (tiebreaker within same TH — matches the order user sees in-game)
_CS_ORDER = [
    "Slayer",
    "gen","Gr8Conqueror",
    "stage6yo","wato","drybonez",
    "Americanpatriot","Big Steppa","SwiftyKinja","stage5yo","DE1",
    "crimpo","Cole","studkiller","rour","MiniPekka","Kizaru","Jac","Halid #1",
    "SurgeGold","Loading…","Sumairu","Pam from HR","louis","imnotstraight10","the beast","seth",
    "arius67'","Marrow","⚡️LSWreckless⚡️","Ste","uhlisuh","SWAGMUFFIN90","Brandon","Pharah",
    "UNSTOPPABLE ADI","MR. ASURAN YT","jj","DandyPickle","F16",
    "Stevie Wonder","das","rinz",
    "Tretor",
]
_CS_RANK = {name: i+1 for i, name in enumerate(_CS_ORDER)}

# ===== PLAYER TAGS (tag → display name, auto-updated by update_tracker.py) =====
PLAYER_TAGS = {
    # AUTO-UPDATED by update_tracker.py
    "#209J8J0RL": "Big Steppa",
    "#20PL28LUQ": "Hunter B",
    "#22JUR20L2": "Buck",
    "#22RQ0QRRL": "FIGHTER",
    "#282LUL20P": "silent killer",
    "#28VU9VCC0": "spawnofwar",
    "#2C9JU8LU": "Woot",
    "#2J9GYQRYC": "Jac",
    "#2PLCQ0RCL": "josh",
    "#2Q9C899CG": "hacker123",
    "#8290JCG8Y": "BUILT DIFFERENT",
    "#82G8C2YJ9": "Slime",
    "#8G8QL98YV": "StopImAsianBro",
    "#8J2V8998": "DE1",
    "#8J9R88QC": "skylaaaa",
    "#8L9J0R2QJ": "SWAGMUFFIN90",
    "#8PR2Q2CJP": "Ryan.",
    "#8UC0RGJL9": "RIPsj",
    "#8YJCVQL9L": "rour",
    "#90QCVGU8U": "Slayer",
    "#98VGCVCCC": "Tretor",
    "#99P9VPUY": "SWAG-YOLO",
    "#99R8208U": "SubZero",
    "#9PCRUJ98": "ZEROSUBS",
    "#9Q2VLQL2R": "Tomahawk",
    "#9QRRRQQG9": "perfectguy10104",
    "#9RQURV0UQ": "•KAILAN•",
    "#9V0QV0JC": "Chestnut",
    "#9V9QUCLJV": "@INSTAGRAM",
    "#CCRL9YRJ": "choiboi601",
    "#CUY9L0UP": "NightCrawler",
    "#G0CCLQ999": "Sus Barney",
    "#G0VGRUCC": "SwiftyKinja",
    "#G228Q2J00": "adran",
    "#G29JL9UYR": "fL4mE",
    "#G99V98V2L": "My name is...",
    "#G9C89L0CR": "aaron88",
    "#G9RY2R9L0": "hood",
    "#GG89UJ8G0": "Kiromiga",
    "#GGCJP909Q": "Anik the great",
    "#GGQLQLVCC": "Good for you",
    "#GGRJCJC0U": "The Black Pearl",
    "#GJ20RJ8RP": "arius67'",
    "#GJ92CG9VL": "Mr.Joshi",
    "#GJLRURGC2": "Cole",
    "#GPLUYRQ9J": "filet minion",
    "#GQJUGLQRQ": "stage6yo",
    "#GQU082R20": "Pratham",
    "#GQVVJUJPR": "hole",
    "#GR8R0R2P0": "MAYKY",
    "#GRCQGPVGC": "BODYITTHEN!",
    "#GRGGPPQ8J": "Pam from HR",
    "#GRRYCUJP8": "crimpo",
    "#GU9VU9G0U": "leo",
    "#GUQLGQL8J": "BARSA",
    "#GV088PV02": "roham",
    "#GV80Y9L0Y": "studkiller",
    "#L82RQV8UP": "YASH",
    "#L8UC9G0U8": "wato",
    "#L9JGLLYQ": "Mason",
    "#LC020U2Q": "drybonez",
    "#LGJ9RC9Y9": "Halid #1",
    "#LPUJPCVGV": "Aye 2",
    "#LPVP8UVU9": "☠️DESTROYER☠️",
    "#LR0CRU9JG": "BSGxZion",
    "#LURRYPLL0": "*iaN*",
    "#LV29URQLP": "tiger king",
    "#P08PJRQU0": "Larry",
    "#P9JPJ80CG": "Aye",
    "#PG8YCC8P9": "Llord_Iyke",
    "#PGLV2YQC": "Kizaru",
    "#PGV8GJULC": "Robin2hood",
    "#PQ98J82PR": "F16",
    "#PRCQVCCV2": "Brandon",
    "#PYC8PLU8": "#AgentKush007",
    "#Q2CRG9RR9": "mothgilf1",
    "#Q88PLUP2P": "Aye 3",
    "#Q8JLVLGL2": "Ashutosh",
    "#Q8JRG00PP": "Dubnation",
    "#Q9GU8LQPV": "Lil Slime",
    "#Q9JVR908R": "mr.allan",
    "#Q9UJG0RJP": "Sumairu",
    "#QCU9UVCU": "king ruf ruf",
    "#QCUCLPPJV": "Gr8Conqueror",
    "#QCV9CUVLR": "wana",
    "#QGGUGUQ98": "Clasher JD",
    "#QGRPYC928": "⚡️LSWreckless⚡️",
    "#QL8CV0P0": "gen",
    "#QLLPQV8VJ": "uhlisuh",
    "#QLPQC0GQ0": "Loading…",
    "#QLYP90RPV": "Ste",
    "#QP0CU0UC8": "stage5yo",
    "#QPLCGG9CR": "St.Markus",
    "#QQCV22LY2": "slogo",
    "#QQYU92VU": "eldude49",
    "#QR8LP8LUL": "jukes\md",
    "#QU9J0RYY8": "Tupac",
    "#QUJLUR02G": "UNSTOPPABLE ADI",
    "#QUQ0RUG29": "rinz",
    "#QURVQ2YGC": "Printemps",
    "#QY99LUG8Q": "Masterp;)",
    "#QYLP02CJ0": "Hoosierdaddy",
    "#QYQU2JYYC": "MR. ASURAN YT",
    "#R00L0CY9C": "MiniPekka",
    "#R02R82YG9": "DandyPickle",
    "#R0GCPRLPL": "jj",
    "#R0RV2P0U0": "Pharah",
    "#R22Q89CCU": "Stevie Wonder",
    "#R2GPPJ220": "das",
    "#R8JRUUQ8V": "de4",
    "#R9QJ8YC8Q": "donation bot DE",
    "#RPL0LQCR": "crispyscool",
    "#RQCJR8JV": "SurgeGold",
    "#U80CVQPU": "William",
    "#UCP22QCU": "Jaier_Kid",
    "#UYLPYCPR": "THÒR",
    "#V2CC2RRP": "-13lackHawk-",
    "#XXXXXXXX": "DisplayName",
    "#Y0UUGPRRU": "Americanpatriot",
    "#Y2G8CC09Q": "jash",
    "#YGQLQ0202": "Ollie",
    "#YLGQ20LP8": "Brodie",
    "#YVCJC0VCQ": "Marrow",
}

# War end time (ISO 8601 UTC) — set by update_tracker.py when a war is active.
# JS uses this to display the smart-capture end time as "Next update" instead of next cron slot.
# Cleared by update_tracker.py when war ends or no war is active.
WAR_END_ISO = ""

# ===== RAW WAR DATA (newest first) =====
WAR_BLOCKS = [
("315051881","1/3/27","can sıkıntısı","30v30","""
#QL8CV0P0|gen|1|19|0|0|0|
#QURVQ2YGC|Printemps|3|19|0|0|0|
#99P9VPUY|SWAG-YOLO|4|19|0|0|0|
#QU9J0RYY8|Tupac|6|18|0|0|0|
#209J8J0RL|Big Steppa|7|18|0|0|0|
#UYLPYCPR|THÒR|8|18|0|0|0|
#RQCJR8JV|SurgeGold|9|18|0|0|0|
#L9JGLLYQ|Mason|10|18|0|0|0|
#GV80Y9L0Y|studkiller|11|18|0|0|0|
#9V0QV0JC|Chestnut|12|18|0|0|0|
#U80CVQPU|William|14|18|0|0|0|
#Q8JRG00PP|Dubnation|16|17|0|0|0|
#QPLCGG9CR|St.Markus|17|17|0|0|0|
#GV088PV02|roham|18|17|0|0|0|
#PGLV2YQC|Kizaru|19|17|0|0|0|
#8PR2Q2CJP|Ryan.|20|17|0|0|0|
#GRRYCUJP8|crimpo|21|17|0|0|0|
#QGGUGUQ98|Clasher JD|22|17|0|0|0|
#2PLCQ0RCL|josh|23|17|0|0|0|
#YVCJC0VCQ|Marrow|24|17|0|0|0|
#PYC8PLU8|#AgentKush007|25|17|0|0|0|
#Q2CRG9RR9|mothgilf1|26|17|0|0|0|
#22RQ0QRRL|FIGHTER|27|17|0|0|0|
#LV29URQLP|tiger king|28|17|0|0|0|
#2J9GYQRYC|Jac|31|16|0|0|0|
#GJ20RJ8RP|arius67'|32|16|0|0|0|
#QR8LP8LUL|jukes\md|33|16|0|0|0|
#GJLRURGC2|Cole|35|16|0|0|0|
#GRGGPPQ8J|Pam from HR|37|15|0|0|0|
#QLYP90RPV|Ste|38|15|0|0|0|
""", True, True),

("215051496","1/2/27","INDO SQUAD","30v30","""
#QL8CV0P0|gen|1|19|1|3|3|1:3:3:19
#QURVQ2YGC|Printemps|3|19|0|0|0|
#99P9VPUY|SWAG-YOLO|4|19|0|0|0|
#QU9J0RYY8|Tupac|6|18|0|0|0|
#UYLPYCPR|THÒR|7|18|0|0|0|
#209J8J0RL|Big Steppa|8|18|1|3|3|6:3:3:18
#L9JGLLYQ|Mason|9|18|1|3|3|9:3:3:18
#GV80Y9L0Y|studkiller|10|18|1|3|3|11:3:3:17
#RQCJR8JV|SurgeGold|11|18|0|0|0|
#9V0QV0JC|Chestnut|12|18|1|3|3|13:3:3:17
#U80CVQPU|William|14|18|1|2|2|15:2:2:17
#Q8JRG00PP|Dubnation|16|17|0|0|0|
#QPLCGG9CR|St.Markus|17|17|0|0|0|
#GV088PV02|roham|18|17|0|0|0|
#PGLV2YQC|Kizaru|19|17|1|3|3|19:3:3:19
#8PR2Q2CJP|Ryan.|20|17|0|0|0|
#QGGUGUQ98|Clasher JD|21|17|1|3|3|22:3:3:18
#GRRYCUJP8|crimpo|22|17|0|0|0|
#2PLCQ0RCL|josh|23|17|1|3|3|24:3:3:18
#PYC8PLU8|#AgentKush007|24|17|1|3|3|27:3:3:19
#22RQ0QRRL|FIGHTER|25|17|1|3|3|34:3:3:17
#Q2CRG9RR9|mothgilf1|26|17|1|3|3|35:3:3:18
#YVCJC0VCQ|Marrow|27|17|0|0|0|
#2J9GYQRYC|Jac|30|16|0|0|0|
#QR8LP8LUL|jukes\md|31|16|0|0|0|
#GJ20RJ8RP|arius67'|32|16|0|0|0|
#GJLRURGC2|Cole|34|16|1|3|3|44:3:3:19
#LV29URQLP|tiger king|36|17|1|3|3|46:3:3:19
#GRGGPPQ8J|Pam from HR|37|15|1|3|3|45:3:3:16
#QLYP90RPV|Ste|38|15|1|3|3|47:3:3:16
""", True, True),

("1231041122","12/31/26","BURMESE FIGHTER","30v30","""
#QL8CV0P0|gen|1|19|2|6|6|4:3:3:19,7:3:3:18
#GQVVJUJPR|hole|2|19|0|0|0|
#QURVQ2YGC|Printemps|3|19|2|5|0|2:2:0:19,3:3:0:19
#99P9VPUY|SWAG-YOLO|4|19|2|6|6|19:3:3:17,20:3:3:16
#209J8J0RL|Big Steppa|5|18|2|6|0|1:3:0:19,2:3:0:19
#L9JGLLYQ|Mason|6|18|2|6|4|2:3:1:19,3:3:3:19
#GV80Y9L0Y|studkiller|7|18|2|4|0|1:2:0:19,2:2:0:19
#RQCJR8JV|SurgeGold|8|18|0|0|0|
#U80CVQPU|William|9|18|2|6|6|5:3:3:18,14:3:3:17
#9V0QV0JC|Chestnut|10|17|2|6|6|9:3:3:17,8:3:3:18
#QPLCGG9CR|St.Markus|11|17|2|6|6|11:3:3:17,6:3:3:18
#Q8JRG00PP|Dubnation|12|17|2|6|6|21:3:3:16,22:3:3:16
#GV088PV02|roham|13|17|2|6|6|1:3:3:19,13:3:3:17
#PGLV2YQC|Kizaru|14|17|2|6|3|14:3:0:17,24:3:3:17
#8PR2Q2CJP|Ryan.|15|17|2|6|6|10:3:3:17,15:3:3:17
#2PLCQ0RCL|josh|16|17|2|6|6|16:3:3:17,17:3:3:17
#GRRYCUJP8|crimpo|17|17|2|6|0|1:3:0:19,2:3:0:19
#PYC8PLU8|#AgentKush007|18|17|2|4|3|18:3:3:17,1:1:0:19
#22RQ0QRRL|FIGHTER|19|17|2|5|5|2:2:2:19,12:3:3:17
#YVCJC0VCQ|Marrow|20|17|0|0|0|
#YGQLQ0202|Ollie|21|16|0|0|0|
#QR8LP8LUL|jukes\md|22|16|2|4|0|30:3:0:13,1:1:0:19
#GJ92CG9VL|Mr.Joshi|23|16|0|0|0|
#GJ20RJ8RP|arius67'|24|16|2|3|0|1:1:0:19,3:2:0:19
#GJLRURGC2|Cole|25|16|1|3|3|30:3:3:13
#LV29URQLP|tiger king|26|16|2|3|0|9:2:0:17,10:1:0:17
#QLYP90RPV|Ste|27|15|2|6|6|23:3:3:16,26:3:3:16
#GRGGPPQ8J|Pam from HR|28|15|2|6|0|30:3:0:13,26:3:0:16
#Y2G8CC09Q|jash|29|15|2|6|6|25:3:3:15,28:3:3:15
#V2CC2RRP|-13lackHawk-|30|14|2|6|6|27:3:3:13,29:3:3:13
"""),

("1229043807","12/29/26","BB GUARDIANS","20v20","""
#QL8CV0P0|gen|1|19|2|6|6|2:3:3:19,4:3:3:18
#GQVVJUJPR|hole|2|19|0|0|0|
#99P9VPUY|SWAG-YOLO|3|19|2|4|0|1:1:0:19,2:3:0:19
#209J8J0RL|Big Steppa|4|18|2|4|0|1:2:0:19,2:2:0:19
#G0VGRUCC|SwiftyKinja|5|18|2|6|4|18:3:3:16,19:3:1:15
#L9JGLLYQ|Mason|6|18|2|3|0|1:1:0:19,2:2:0:19
#GV80Y9L0Y|studkiller|7|18|2|6|6|8:3:3:18,7:3:3:18
#RQCJR8JV|SurgeGold|8|18|2|6|0|1:3:0:19,2:3:0:19
#U80CVQPU|William|9|18|2|6|6|14:3:3:17,15:3:3:17
#Q8JRG00PP|Dubnation|10|17|2|6|6|1:3:3:19,3:3:3:19
#QPLCGG9CR|St.Markus|11|17|2|5|3|9:3:3:17,1:2:0:19
#GV088PV02|roham|12|17|2|6|6|13:3:3:17,10:3:3:17
#8PR2Q2CJP|Ryan.|13|17|2|6|6|11:3:3:17,12:3:3:17
#GRRYCUJP8|crimpo|14|17|2|6|6|16:3:3:16,17:3:3:16
#YVCJC0VCQ|Marrow|15|17|2|5|0|20:3:0:15,15:2:0:17
#22RQ0QRRL|FIGHTER|16|17|2|6|6|6:3:3:18,5:3:3:18
#QR8LP8LUL|jukes\md|17|16|2|4|0|15:1:0:17,17:3:0:16
#GRGGPPQ8J|Pam from HR|18|15|2|6|0|20:3:0:15,19:3:0:15
#P9JPJ80CG|Aye|19|15|0|0|0|
#V2CC2RRP|-13lackHawk-|20|14|2|5|5|20:3:3:15,19:2:2:15
"""),

("1227052751","12/27/26","The Knights","20v20","""
#QL8CV0P0|gen|1|19|2|6|0|1:3:0:19,2:3:0:19
#99P9VPUY|SWAG-YOLO|2|19|2|6|4|2:3:3:19,9:3:1:18
#209J8J0RL|Big Steppa|3|18|2|6|6|1:3:3:19,3:3:3:19
#G0VGRUCC|SwiftyKinja|4|18|2|3|0|1:2:0:19,2:1:0:19
#UYLPYCPR|THÒR|5|18|2|6|6|16:3:3:16,17:3:3:16
#L9JGLLYQ|Mason|6|18|2|5|0|1:2:0:19,2:3:0:19
#GV80Y9L0Y|studkiller|7|18|2|6|6|6:3:3:18,8:3:3:18
#RQCJR8JV|SurgeGold|8|18|2|6|0|1:3:0:19,2:3:0:19
#QPLCGG9CR|St.Markus|9|17|2|5|0|9:3:0:18,1:2:0:19
#Q8JRG00PP|Dubnation|10|17|2|5|2|9:2:2:18,1:3:0:19
#GV088PV02|roham|11|17|2|6|6|4:3:3:18,5:3:3:18
#PGLV2YQC|Kizaru|12|17|1|3|3|12:3:3:17
#U80CVQPU|William|13|17|2|6|3|14:3:3:17,1:3:0:19
#QGGUGUQ98|Clasher JD|14|17|2|5|5|11:3:3:17,13:2:2:17
#GRRYCUJP8|crimpo|15|17|2|6|4|13:3:1:17,15:3:3:18
#YVCJC0VCQ|Marrow|16|16|2|6|0|15:3:0:18,18:3:0:16
#9QRRRQQG9|perfectguy10104|17|16|2|6|3|18:3:3:16,10:3:0:17
#22RQ0QRRL|FIGHTER|18|16|2|6|6|10:3:3:17,7:3:3:18
#GJ20RJ8RP|arius67'|19|16|2|6|6|19:3:3:17,20:3:3:15
#GJLRURGC2|Cole|20|16|2|4|0|2:2:0:19,4:2:0:18
"""),

("1225042007","12/25/26","WE THE INDIANS","25v25","""
#QL8CV0P0|gen|1|19|2|6|6|1:3:3:19,2:3:3:19
#GQVVJUJPR|hole|2|19|0|0|0|
#99P9VPUY|SWAG-YOLO|3|19|2|4|0|1:3:0:19,2:1:0:19
#209J8J0RL|Big Steppa|4|18|2|6|0|2:3:0:19,1:3:0:19
#G0VGRUCC|SwiftyKinja|5|18|2|6|6|5:3:3:18,4:3:3:19
#L9JGLLYQ|Mason|6|18|2|5|0|1:2:0:19,2:3:0:19
#GV80Y9L0Y|studkiller|7|18|2|6|6|7:3:3:17,22:3:3:16
#RQCJR8JV|SurgeGold|8|18|2|6|0|1:3:0:19,2:3:0:19
#QPLCGG9CR|St.Markus|9|17|2|5|0|4:2:0:19,9:3:0:17
#Q8JRG00PP|Dubnation|10|17|2|6|6|21:3:3:16,23:3:3:15
#GV088PV02|roham|11|17|2|6|6|10:3:3:17,9:3:3:17
#8PR2Q2CJP|Ryan.|12|17|2|6|6|12:3:3:17,15:3:3:17
#U80CVQPU|William|13|17|2|6|6|16:3:3:17,8:3:3:17
#QGGUGUQ98|Clasher JD|14|17|2|6|6|24:3:3:14,25:3:3:14
#GRRYCUJP8|crimpo|15|17|2|5|3|17:3:3:19,1:2:0:19
#PYC8PLU8|#AgentKush007|16|17|2|6|6|13:3:3:17,6:3:3:18
#2PLCQ0RCL|josh|17|16|2|6|6|18:3:3:17,19:3:3:16
#YVCJC0VCQ|Marrow|18|16|2|6|0|22:3:0:16,25:3:0:14
#9QRRRQQG9|perfectguy10104|19|16|1|2|0|7:2:0:17
#22RQ0QRRL|FIGHTER|20|16|2|6|6|20:3:3:16,14:3:3:17
#QR8LP8LUL|jukes\md|21|16|2|6|0|18:3:0:17,25:3:0:14
#GJ20RJ8RP|arius67'|22|16|2|6|6|3:3:3:19,11:3:3:17
#GJLRURGC2|Cole|23|16|1|3|0|10:3:0:17
#QLYP90RPV|Ste|24|15|0|0|0|
#GRGGPPQ8J|Pam from HR|25|15|0|0|0|
"""),

("1223015446","12/23/26","PHANTOM TROUPE","30v30","""
#QL8CV0P0|gen|1|19|2|6|1|1:3:1:19,2:3:0:19
#QURVQ2YGC|Printemps|2|19|2|5|0|20:2:0:16,23:3:0:15
#99P9VPUY|SWAG-YOLO|3|19|2|6|6|3:3:3:19,17:3:3:16
#209J8J0RL|Big Steppa|4|18|0|0|0|
#G0VGRUCC|SwiftyKinja|5|18|2|6|6|4:3:3:18,5:3:3:18
#UYLPYCPR|THÒR|6|18|1|2|0|1:2:0:19
#L9JGLLYQ|Mason|7|18|2|3|0|1:1:0:19,2:2:0:19
#RQCJR8JV|SurgeGold|8|18|2|4|0|1:2:0:19,2:2:0:19
#Q8JRG00PP|Dubnation|9|17|2|6|6|8:3:3:17,7:3:3:17
#QPLCGG9CR|St.Markus|10|17|2|5|3|14:3:3:17,1:2:0:19
#GV088PV02|roham|11|17|2|6|6|18:3:3:17,21:3:3:15
#PGLV2YQC|Kizaru|12|17|1|3|3|12:3:3:17
#8PR2Q2CJP|Ryan.|13|17|2|6|6|11:3:3:17,9:3:3:17
#U80CVQPU|William|14|17|2|6|6|13:3:3:18,10:3:3:17
#QGGUGUQ98|Clasher JD|15|17|2|5|3|2:2:0:19,26:3:3:14
#GRRYCUJP8|crimpo|16|17|2|5|1|2:3:1:19,1:2:0:19
#PYC8PLU8|#AgentKush007|17|17|2|4|4|6:3:3:17,1:1:1:19
#2PLCQ0RCL|josh|18|16|2|6|4|30:3:3:13,27:3:1:14
#YVCJC0VCQ|Marrow|19|16|2|5|4|1:2:1:19,22:3:3:15
#9QRRRQQG9|perfectguy10104|20|16|2|5|3|20:3:3:16,6:2:0:17
#LV29URQLP|tiger king|21|16|2|4|3|24:3:3:17,1:1:0:19
#22RQ0QRRL|FIGHTER|22|16|2|5|5|19:3:3:16,2:2:2:19
#QR8LP8LUL|jukes\md|23|16|2|4|0|13:1:0:18,24:3:0:17
#GJ20RJ8RP|arius67'|24|16|2|5|3|1:2:0:19,23:3:3:15
#GR8R0R2P0|MAYKY|25|16|0|0|0|
#GJLRURGC2|Cole|26|16|2|6|6|15:3:3:17,16:3:3:16
#QLYP90RPV|Ste|27|15|0|0|0|
#GRGGPPQ8J|Pam from HR|28|15|2|5|0|21:2:0:15,23:3:0:15
#Y2G8CC09Q|jash|29|15|2|6|6|25:3:3:15,28:3:3:14
#V2CC2RRP|-13lackHawk-|30|14|2|5|5|29:3:3:14,27:2:2:14
"""),

("1221015913","12/21/26","20,000 Leagues","30v30","""
#QL8CV0P0|gen|1|19|2|6|3|1:3:1:19,2:3:2:19
#QURVQ2YGC|Printemps|2|19|2|2|0|4:1:0:18,5:1:0:18
#209J8J0RL|Big Steppa|3|18|2|4|4|3:3:3:18,2:1:1:19
#G0VGRUCC|SwiftyKinja|4|18|2|6|6|4:3:3:18,5:3:3:18
#L9JGLLYQ|Mason|5|18|2|3|2|1:2:2:19,2:1:0:19
#RQCJR8JV|SurgeGold|6|18|2|3|0|1:2:0:19,2:1:0:19
#99P9VPUY|SWAG-YOLO|7|19|2|6|6|21:3:3:16,22:3:3:16
#Q8JRG00PP|Dubnation|8|17|2|5|3|1:2:0:19,8:3:3:18
#GV088PV02|roham|9|17|2|6|6|19:3:3:16,20:3:3:16
#PGLV2YQC|Kizaru|10|17|2|6|1|17:3:1:16,2:3:0:19
#QGGUGUQ98|Clasher JD|11|17|2|6|6|11:3:3:17,9:3:3:18
#U80CVQPU|William|12|17|2|5|0|12:3:0:17,1:2:0:19
#GRRYCUJP8|crimpo|13|17|2|6|6|7:3:3:18,6:3:3:19
#8PR2Q2CJP|Ryan.|14|17|2|6|6|15:3:3:17,14:3:3:17
#2PLCQ0RCL|josh|15|16|2|5|5|17:2:2:16,18:3:3:16
#YVCJC0VCQ|Marrow|16|16|2|6|0|23:3:0:16,26:3:0:15
#2J9GYQRYC|Jac|17|16|0|0|0|
#22RQ0QRRL|FIGHTER|18|16|2|4|3|23:3:3:16,2:1:0:19
#YGQLQ0202|Ollie|19|16|0|0|0|
#LV29URQLP|tiger king|20|16|2|6|6|12:3:3:17,16:3:3:17
#GR8R0R2P0|MAYKY|21|16|0|0|0|
#QR8LP8LUL|jukes\md|22|16|2|6|6|13:3:3:17,30:3:3:10
#GJ92CG9VL|Mr.Joshi|23|16|0|0|0|
#GJ20RJ8RP|arius67'|24|16|2|4|3|26:3:3:15,1:1:0:19
#GJLRURGC2|Cole|25|16|2|6|6|24:3:3:16,25:3:3:16
#PYC8PLU8|#AgentKush007|26|16|2|4|3|10:3:3:17,2:1:0:19
#QLYP90RPV|Ste|27|15|2|5|1|27:3:1:15,19:2:0:16
#GRGGPPQ8J|Pam from HR|28|15|2|6|0|27:3:0:15,26:3:0:15
#Y2G8CC09Q|jash|29|15|1|3|3|28:3:3:15
#V2CC2RRP|-13lackHawk-|30|14|2|5|5|29:3:3:11,27:2:2:15
"""),

("1219024610","12/19/26","✴WAR WARRIOR✴","30v30","""
#QL8CV0P0|gen|1|19|2|6|6|1:3:3:19,2:3:3:18
#209J8J0RL|Big Steppa|2|18|2|6|0|1:3:0:19,2:3:0:18
#G0VGRUCC|SwiftyKinja|3|18|2|6|6|18:3:3:16,20:3:3:16
#UYLPYCPR|THÒR|4|18|2|6|6|21:3:3:16,22:3:3:16
#L9JGLLYQ|Mason|5|18|2|6|6|3:3:3:18,5:3:3:18
#RQCJR8JV|SurgeGold|6|18|0|0|0|
#99P9VPUY|SWAG-YOLO|7|19|2|6|3|4:3:2:19,6:3:1:17
#Q8JRG00PP|Dubnation|8|17|2|6|6|8:3:3:17,13:3:3:17
#GV088PV02|roham|9|17|2|6|6|17:3:3:16,14:3:3:17
#PGLV2YQC|Kizaru|10|17|1|3|3|10:3:3:18
#QGGUGUQ98|Clasher JD|11|17|2|5|5|9:3:3:17,6:2:2:17
#8PR2Q2CJP|Ryan.|12|17|0|0|0|
#GRRYCUJP8|crimpo|13|17|2|6|0|1:3:0:19,2:3:0:18
#2PLCQ0RCL|josh|14|16|2|6|6|25:3:3:15,27:3:3:15
#YVCJC0VCQ|Marrow|15|16|2|6|5|12:3:2:17,16:3:3:18
#2J9GYQRYC|Jac|16|16|0|0|0|
#22RQ0QRRL|FIGHTER|17|16|2|4|4|7:3:3:17,4:1:1:19
#9QRRRQQG9|perfectguy10104|18|16|2|5|0|6:2:0:17,7:3:0:17
#LV29URQLP|tiger king|19|16|2|4|4|11:3:3:17,12:1:1:17
#YGQLQ0202|Ollie|20|16|1|3|3|23:3:3:16
#GR8R0R2P0|MAYKY|21|16|0|0|0|
#GJ20RJ8RP|arius67'|22|16|2|6|6|26:3:3:15,28:3:3:15
#QR8LP8LUL|jukes\md|23|16|2|5|0|10:3:0:18,4:2:0:19
#GJ92CG9VL|Mr.Joshi|24|16|0|0|0|
#GJLRURGC2|Cole|25|16|2|6|6|15:3:3:16,24:3:3:16
#PYC8PLU8|#AgentKush007|26|16|2|5|3|19:3:3:16,2:2:0:18
#QLYP90RPV|Ste|27|15|2|6|0|16:3:0:18,14:3:0:17
#GRGGPPQ8J|Pam from HR|28|15|2|6|6|29:3:3:13,30:3:3:13
#8L9J0R2QJ|SWAGMUFFIN90|29|15|0|0|0|
#P9JPJ80CG|Aye|30|15|0|0|0|
"""),

("1217025327","12/17/26","jogja comunity","25v25","""
#QL8CV0P0|gen|1|19|2|6|0|1:3:0:19,2:3:0:19
#G0VGRUCC|SwiftyKinja|2|18|2|6|0|1:3:0:19,2:3:0:19
#209J8J0RL|Big Steppa|3|18|2|6|6|20:3:3:15,22:3:3:16
#UYLPYCPR|THÒR|4|18|1|3|3|3:3:3:18
#GV80Y9L0Y|studkiller|5|18|2|5|0|1:3:0:19,2:2:0:19
#L9JGLLYQ|Mason|6|18|2|5|0|1:2:0:19,2:3:0:19
#99P9VPUY|SWAG-YOLO|7|18|2|6|6|6:3:3:18,5:3:3:18
#RQCJR8JV|SurgeGold|8|17|2|4|0|1:1:0:19,2:3:0:19
#Q8JRG00PP|Dubnation|9|17|2|6|6|2:3:3:19,7:3:3:17
#GV088PV02|roham|10|17|2|6|6|17:3:3:16,18:3:3:16
#PGLV2YQC|Kizaru|11|17|2|6|3|4:3:3:18,11:3:0:17
#QGGUGUQ98|Clasher JD|12|17|2|6|6|12:3:3:17,9:3:3:18
#8PR2Q2CJP|Ryan.|13|17|0|0|0|
#GRRYCUJP8|crimpo|14|17|2|6|6|21:3:3:15,23:3:3:16
#2PLCQ0RCL|josh|15|16|2|3|0|1:1:0:19,2:2:0:19
#YVCJC0VCQ|Marrow|16|16|2|6|3|16:3:3:16,13:3:0:17
#22RQ0QRRL|FIGHTER|17|16|2|6|6|10:3:3:17,11:3:3:17
#LV29URQLP|tiger king|18|16|2|6|6|24:3:3:16,25:3:3:16
#GR8R0R2P0|MAYKY|19|16|2|2|0|2:1:0:19,3:1:0:18
#GJ20RJ8RP|arius67'|20|16|2|5|3|8:2:0:17,15:3:3:16
#GJ92CG9VL|Mr.Joshi|21|16|0|0|0|
#QR8LP8LUL|jukes\md|22|16|2|5|5|14:3:3:17,8:2:2:17
#GJLRURGC2|Cole|23|16|2|6|4|8:3:1:17,19:3:3:15
#PYC8PLU8|#AgentKush007|24|16|2|6|6|13:3:3:17,1:3:3:19
#QLYP90RPV|Ste|25|15|0|0|0|
"""),

("1215032250","12/15/26","•Immortal•","25v25","""
#QL8CV0P0|gen|1|19|2|5|5|1:3:3:19,2:2:2:19
#209J8J0RL|Big Steppa|2|18|2|5|0|1:2:0:19,2:3:0:19
#G0VGRUCC|SwiftyKinja|3|18|2|6|4|7:3:1:17,20:3:3:15
#GV80Y9L0Y|studkiller|4|18|2|6|3|18:3:3:16,1:3:0:19
#L9JGLLYQ|Mason|5|18|2|4|0|1:2:0:19,2:2:0:19
#RQCJR8JV|SurgeGold|6|17|0|0|0|
#Q8JRG00PP|Dubnation|7|17|2|6|4|2:3:1:19,15:3:3:16
#GV088PV02|roham|8|17|2|6|6|3:3:3:18,4:3:3:18
#PGLV2YQC|Kizaru|9|17|1|3|0|10:3:0:17
#QGGUGUQ98|Clasher JD|10|17|2|4|4|6:2:2:17,7:2:2:17
#8PR2Q2CJP|Ryan.|11|17|2|6|2|12:3:1:17,11:3:1:16
#GRRYCUJP8|crimpo|12|17|2|6|0|1:3:0:19,2:3:0:19
#2PLCQ0RCL|josh|13|16|2|5|5|13:3:3:16,11:2:2:16
#YVCJC0VCQ|Marrow|14|16|2|6|6|14:3:3:16,17:3:3:16
#2J9GYQRYC|Jac|15|16|0|0|0|
#LV29URQLP|tiger king|16|16|2|5|5|12:2:2:17,9:3:3:17
#22RQ0QRRL|FIGHTER|17|16|2|6|4|6:3:1:17,8:3:3:17
#YGQLQ0202|Ollie|18|16|0|0|0|
#9QRRRQQG9|perfectguy10104|19|16|1|3|3|19:3:3:15
#QR8LP8LUL|jukes\md|20|16|2|4|0|12:3:0:17,10:1:0:17
#GJ20RJ8RP|arius67'|21|16|2|6|3|23:3:3:13,1:3:0:19
#GJLRURGC2|Cole|22|16|2|4|3|16:3:3:16,7:1:0:17
#PYC8PLU8|#AgentKush007|23|16|2|6|6|10:3:3:17,5:3:3:18
#QLYP90RPV|Ste|24|15|2|6|6|21:3:3:14,22:3:3:13
#Y2G8CC09Q|jash|25|15|2|6|6|24:3:3:11,25:3:3:9
"""),

("1213030344","12/13/26","Nagora-NAGATO☘️","25v25","""
#QL8CV0P0|gen|1|19|2|6|4|15:3:1:17,16:3:3:16
#209J8J0RL|Big Steppa|2|18|2|5|5|4:3:3:18,5:2:2:17
#G0VGRUCC|SwiftyKinja|3|18|2|6|4|6:3:3:17,5:3:1:17
#L9JGLLYQ|Mason|4|18|2|6|6|2:3:3:18,3:3:3:18
#RQCJR8JV|SurgeGold|5|17|2|2|0|1:1:0:19,2:1:0:18
#Q8JRG00PP|Dubnation|6|17|2|6|6|17:3:3:16,18:3:3:16
#GV088PV02|roham|7|17|2|6|6|1:3:3:19,7:3:3:17
#PGLV2YQC|Kizaru|8|17|1|3|3|22:3:3:16
#QGGUGUQ98|Clasher JD|9|17|2|6|4|9:3:3:17,11:3:1:17
#8PR2Q2CJP|Ryan.|10|17|2|6|6|12:3:3:17,13:3:3:17
#2PLCQ0RCL|josh|11|16|2|4|0|1:2:0:19,2:2:0:18
#YVCJC0VCQ|Marrow|12|16|2|6|2|21:3:1:16,24:3:1:15
#2J9GYQRYC|Jac|13|16|2|3|0|25:1:0:15,24:2:0:15
#22RQ0QRRL|FIGHTER|14|16|2|6|6|14:3:3:17,10:3:3:17
#LV29URQLP|tiger king|15|16|2|4|4|11:2:2:17,15:2:2:17
#9QRRRQQG9|perfectguy10104|16|16|2|6|3|19:3:3:16,5:3:0:17
#GR8R0R2P0|MAYKY|17|16|0|0|0|
#GJ20RJ8RP|arius67'|18|16|2|6|0|2:3:0:18,3:3:0:18
#G228Q2J00|adran|19|16|0|0|0|
#QR8LP8LUL|jukes\md|20|16|2|6|3|23:3:3:16,25:3:0:15
#GJLRURGC2|Cole|21|16|2|4|4|21:2:2:16,20:2:2:16
#GRRYCUJP8|crimpo|22|17|2|6|0|1:3:0:19,2:3:0:18
#PYC8PLU8|#AgentKush007|23|16|2|6|4|8:3:3:17,20:3:1:16
#QLYP90RPV|Ste|24|15|2|6|0|23:3:0:16,15:3:0:17
#Y2G8CC09Q|jash|25|15|2|5|5|25:3:3:15,24:2:2:15
"""),

("1211003424","12/11/26","大丈夫当如是","30v30","""
#QL8CV0P0|gen|1|19|2|5|5|1:2:2:19,9:3:3:17
#QY99LUG8Q|Masterp;)|2|19|0|0|0|
#G0VGRUCC|SwiftyKinja|3|18|2|6|4|24:3:1:16,27:3:3:14
#209J8J0RL|Big Steppa|4|18|2|4|3|1:1:0:19,23:3:3:16
#L9JGLLYQ|Mason|5|18|2|6|6|3:3:3:19,2:3:3:19
#RQCJR8JV|SurgeGold|6|17|1|2|0|1:2:0:19
#Q8JRG00PP|Dubnation|7|17|2|6|6|6:3:3:18,14:3:3:16
#GV088PV02|roham|8|17|2|6|6|4:3:3:19,5:3:3:19
#PGLV2YQC|Kizaru|9|17|1|3|0|9:3:0:17
#QGGUGUQ98|Clasher JD|10|17|2|5|3|10:3:3:17,1:2:0:19
#PYC8PLU8|#AgentKush007|11|16|2|5|3|21:3:3:16,1:2:0:19
#2PLCQ0RCL|josh|12|16|2|6|6|12:3:3:16,13:3:3:16
#YVCJC0VCQ|Marrow|13|16|2|5|3|20:3:3:16,1:2:0:19
#2J9GYQRYC|Jac|14|16|2|6|6|17:3:3:16,19:3:3:16
#22RQ0QRRL|FIGHTER|15|16|2|4|3|22:3:3:15,1:1:0:19
#YGQLQ0202|Ollie|16|16|0|0|0|
#LV29URQLP|tiger king|17|16|2|3|3|30:3:3:14,1:0:0:19
#9QRRRQQG9|perfectguy10104|18|16|2|6|3|18:3:3:16,9:3:0:17
#G0CCLQ999|Sus Barney|19|16|0|0|0|
#GR8R0R2P0|MAYKY|20|16|0|0|0|
#GJ92CG9VL|Mr.Joshi|21|16|0|0|0|
#GJ20RJ8RP|arius67'|22|16|2|5|0|1:2:0:19,2:3:0:19
#QR8LP8LUL|jukes\md|23|16|2|6|6|16:3:3:18,7:3:3:18
#GJLRURGC2|Cole|24|16|2|6|6|15:3:3:16,11:3:3:17
#8PR2Q2CJP|Ryan.|25|17|2|6|6|25:3:3:16,8:3:3:17
#GRRYCUJP8|crimpo|26|16|1|3|1|1:3:1:19
#QLYP90RPV|Ste|27|15|0|0|0|
#GRGGPPQ8J|Pam from HR|28|15|0|0|0|
#Y2G8CC09Q|jash|29|15|2|5|5|26:3:3:16,24:2:2:16
#V2CC2RRP|-13lackHawk-|30|13|2|6|6|29:3:3:16,28:3:3:16
"""),

("820114173","12/8/26","Baka","30v30","""
#QL8CV0P0|gen|1|19|1|2|2|1:2:2:19
#QY99LUG8Q|Masterp;)|2|18|1|2|2|2:2:2:19
#G0VGRUCC|SwiftyKinja|5|18|1|2|2|3:2:2:19
#209J8J0RL|Big Steppa|6|18|1|2|2|4:2:2:19
#UYLPYCPR|THÒR|7|18|1|3|3|5:3:3:18
#GV80Y9L0Y|studkiller|8|18|1|2|2|6:2:2:18
#L9JGLLYQ|Mason|9|18|1|2|2|8:2:2:18
#RQCJR8JV|SurgeGold|12|17|1|3|3|26:3:3:15
#82G8C2YJ9|Slime|13|17|1|3|3|11:3:3:17
#QPLCGG9CR|St.Markus|15|17|1|3|3|12:3:3:17
#Q8JRG00PP|Dubnation|16|17|1|3|3|13:3:3:18
#GV088PV02|roham|17|17|1|3|3|14:3:3:16
#PGLV2YQC|Kizaru|18|17|1|3|3|15:3:3:16
#QGGUGUQ98|Clasher JD|20|17|1|3|3|16:3:3:16
#PYC8PLU8|#AgentKush007|21|16|1|3|3|17:3:3:17
#2PLCQ0RCL|josh|22|16|1|3|3|18:3:3:16
#YVCJC0VCQ|Marrow|23|16|1|3|3|19:3:3:16
#22RQ0QRRL|FIGHTER|25|16|1|3|3|20:3:3:16
#2J9GYQRYC|Jac|26|16|1|2|2|21:2:2:16
#9QRRRQQG9|perfectguy10104|27|16|1|3|3|22:3:3:16
#LV29URQLP|tiger king|28|16|1|3|3|23:3:3:18
#GR8R0R2P0|MAYKY|30|16|1|3|3|27:3:3:15
#Q2CRG9RR9|mothgilf1|32|16|1|2|2|25:2:2:15
#GJ20RJ8RP|arius67'|33|16|1|3|3|9:3:3:18
#QR8LP8LUL|jukes\md|34|16|1|3|3|24:3:3:17
#GUQLGQL8J|BARSA|36|16|1|3|3|32:3:3:15
#GJLRURGC2|Cole|37|16|1|3|3|33:3:3:15
#8PR2Q2CJP|Ryan.|39|17|1|3|3|34:3:3:18
#GRRYCUJP8|crimpo|40|16|1|3|3|36:3:3:15
#QLYP90RPV|Ste|42|15|1|3|3|37:3:3:15
""", False, True),

("819402473","12/8/26","Baka","30v30","""
#QL8CV0P0|gen|1|19|0|0|0|
#QY99LUG8Q|Masterp;)|2|18|0|0|0|
#G0VGRUCC|SwiftyKinja|5|18|0|0|0|
#209J8J0RL|Big Steppa|6|18|0|0|0|
#UYLPYCPR|THÒR|7|18|0|0|0|
#GV80Y9L0Y|studkiller|8|18|0|0|0|
#L9JGLLYQ|Mason|9|18|0|0|0|
#RQCJR8JV|SurgeGold|12|17|0|0|0|
#82G8C2YJ9|Slime|13|17|0|0|0|
#QPLCGG9CR|St.Markus|15|17|0|0|0|
#Q8JRG00PP|Dubnation|16|17|0|0|0|
#GV088PV02|roham|17|17|0|0|0|
#PGLV2YQC|Kizaru|18|17|0|0|0|
#QGGUGUQ98|Clasher JD|20|17|0|0|0|
#PYC8PLU8|#AgentKush007|21|16|0|0|0|
#2PLCQ0RCL|josh|22|16|0|0|0|
#YVCJC0VCQ|Marrow|23|16|0|0|0|
#22RQ0QRRL|FIGHTER|25|16|0|0|0|
#2J9GYQRYC|Jac|26|16|0|0|0|
#9QRRRQQG9|perfectguy10104|27|16|0|0|0|
#LV29URQLP|tiger king|28|16|0|0|0|
#GR8R0R2P0|MAYKY|30|16|0|0|0|
#Q2CRG9RR9|mothgilf1|32|16|0|0|0|
#GJ20RJ8RP|arius67'|33|16|0|0|0|
#QR8LP8LUL|jukes\md|34|16|0|0|0|
#GUQLGQL8J|BARSA|36|16|0|0|0|
#GJLRURGC2|Cole|37|16|0|0|0|
#8PR2Q2CJP|Ryan.|39|17|0|0|0|
#GRRYCUJP8|crimpo|40|16|0|0|0|
#QLYP90RPV|Ste|42|15|0|0|0|
""", True, True),

("719402180","12/7/26","2A1A","30v30","""
#QL8CV0P0|gen|1|19|1|3|3|1:3:3:19
#QY99LUG8Q|Masterp;)|2|18|1|3|3|2:3:3:19
#G0VGRUCC|SwiftyKinja|5|18|1|2|2|3:2:2:18
#UYLPYCPR|THÒR|6|18|1|3|3|26:3:3:16
#209J8J0RL|Big Steppa|7|18|1|3|3|6:3:3:18
#GV80Y9L0Y|studkiller|8|18|1|3|3|7:3:3:18
#L9JGLLYQ|Mason|9|18|1|3|3|9:3:3:17
#RQCJR8JV|SurgeGold|12|17|1|3|3|10:3:3:17
#82G8C2YJ9|Slime|13|17|1|3|3|11:3:3:17
#QPLCGG9CR|St.Markus|15|17|1|3|3|12:3:3:17
#Q8JRG00PP|Dubnation|16|17|1|3|3|13:3:3:17
#GV088PV02|roham|17|17|1|3|3|14:3:3:17
#PGLV2YQC|Kizaru|18|17|1|3|3|15:3:3:17
#QGGUGUQ98|Clasher JD|20|17|1|3|3|16:3:3:17
#PYC8PLU8|#AgentKush007|21|16|1|3|3|17:3:3:17
#2PLCQ0RCL|josh|22|16|1|3|3|18:3:3:17
#YVCJC0VCQ|Marrow|23|16|1|2|2|19:2:2:16
#2J9GYQRYC|Jac|25|16|1|3|3|20:3:3:16
#22RQ0QRRL|FIGHTER|26|16|1|3|3|21:3:3:17
#9QRRRQQG9|perfectguy10104|27|16|1|3|3|22:3:3:16
#LV29URQLP|tiger king|28|16|1|3|3|23:3:3:16
#GR8R0R2P0|MAYKY|30|16|1|3|3|27:3:3:16
#Q2CRG9RR9|mothgilf1|32|16|1|3|3|25:3:3:15
#GJ20RJ8RP|arius67'|33|16|1|3|3|4:3:3:18
#QR8LP8LUL|jukes\md|34|16|1|3|3|24:3:3:16
#GUQLGQL8J|BARSA|36|16|1|3|3|29:3:3:15
#GJLRURGC2|Cole|37|16|1|3|3|30:3:3:17
#8PR2Q2CJP|Ryan.|39|17|1|3|3|31:3:3:14
#GRRYCUJP8|crimpo|40|16|1|3|3|32:3:3:14
#QLYP90RPV|Ste|42|15|1|3|3|35:3:3:12
""", False, True),

("619181109","12/6/26","Flan","30v30","""
#QL8CV0P0|gen|1|19|1|3|3|1:3:3:19
#QY99LUG8Q|Masterp;)|2|18|1|2|2|2:2:2:19
#G0VGRUCC|SwiftyKinja|5|18|1|1|1|3:1:1:19
#UYLPYCPR|THÒR|6|18|1|3|3|4:3:3:19
#209J8J0RL|Big Steppa|7|18|1|1|1|5:1:1:19
#GV80Y9L0Y|studkiller|8|18|1|2|2|6:2:2:19
#L9JGLLYQ|Mason|9|18|1|3|3|7:3:3:19
#RQCJR8JV|SurgeGold|12|17|1|3|3|8:3:3:19
#82G8C2YJ9|Slime|13|17|1|3|3|9:3:3:18
#QPLCGG9CR|St.Markus|15|17|1|3|3|10:3:3:18
#Q8JRG00PP|Dubnation|16|17|1|2|2|11:2:2:18
#GV088PV02|roham|17|17|1|3|3|12:3:3:18
#PGLV2YQC|Kizaru|18|17|1|2|2|14:2:2:17
#QGGUGUQ98|Clasher JD|20|17|1|2|2|15:2:2:17
#PYC8PLU8|#AgentKush007|21|16|1|3|3|30:3:3:16
#2PLCQ0RCL|josh|22|16|1|3|3|18:3:3:17
#YVCJC0VCQ|Marrow|23|16|1|3|3|19:3:3:17
#2J9GYQRYC|Jac|24|16|1|1|1|20:1:1:17
#22RQ0QRRL|FIGHTER|25|16|1|3|3|21:3:3:17
#LV29URQLP|tiger king|26|16|1|2|2|22:2:2:16
#9QRRRQQG9|perfectguy10104|27|16|1|3|3|24:3:3:16
#GR8R0R2P0|MAYKY|30|16|1|3|3|31:3:3:16
#Q2CRG9RR9|mothgilf1|32|16|1|3|3|27:3:3:16
#QR8LP8LUL|jukes\md|33|16|1|3|3|28:3:3:17
#GJ20RJ8RP|arius67'|34|16|1|3|3|17:3:3:17
#GUQLGQL8J|BARSA|36|16|1|3|3|36:3:3:15
#GJLRURGC2|Cole|37|16|1|3|3|33:3:3:16
#8PR2Q2CJP|Ryan.|39|17|1|3|3|34:3:3:16
#GRRYCUJP8|crimpo|40|16|1|3|3|26:3:3:17
#QLYP90RPV|Ste|42|15|1|3|3|37:3:3:16
""", False, True),

("519180327","12/5/26","J. ALLSTARS 2","30v30","""
#QL8CV0P0|gen|1|19|1|3|3|1:3:3:19
#QY99LUG8Q|Masterp;)|2|18|1|2|2|2:2:2:19
#G0VGRUCC|SwiftyKinja|5|18|1|3|3|3:3:3:19
#209J8J0RL|Big Steppa|6|18|1|3|3|4:3:3:19
#UYLPYCPR|THÒR|7|18|1|1|1|5:1:1:19
#GV80Y9L0Y|studkiller|8|18|1|1|1|6:1:1:19
#L9JGLLYQ|Mason|9|18|1|3|3|7:3:3:19
#82G8C2YJ9|Slime|12|17|1|2|2|9:2:2:19
#RQCJR8JV|SurgeGold|13|17|1|3|3|10:3:3:19
#QPLCGG9CR|St.Markus|15|17|1|2|2|11:2:2:19
#Q8JRG00PP|Dubnation|16|17|1|2|2|12:2:2:19
#GV088PV02|roham|17|17|1|3|3|13:3:3:19
#PGLV2YQC|Kizaru|18|17|1|3|3|14:3:3:19
#QGGUGUQ98|Clasher JD|20|17|1|3|3|33:3:3:15
#GRRYCUJP8|crimpo|21|16|1|3|3|16:3:3:18
#2PLCQ0RCL|josh|22|16|1|2|2|17:2:2:18
#PYC8PLU8|#AgentKush007|23|16|1|2|2|19:2:2:18
#YVCJC0VCQ|Marrow|24|16|1|2|2|18:2:2:18
#22RQ0QRRL|FIGHTER|25|16|1|3|3|31:3:3:16
#LV29URQLP|tiger king|26|16|1|2|2|22:2:2:18
#2J9GYQRYC|Jac|27|16|1|2|2|23:2:2:18
#YGQLQ0202|Ollie|28|16|1|2|2|25:2:2:17
#9QRRRQQG9|perfectguy10104|30|16|1|3|3|27:3:3:17
#GR8R0R2P0|MAYKY|31|16|1|3|3|46:3:3:13
#Q2CRG9RR9|mothgilf1|32|16|1|3|3|30:3:3:16
#QR8LP8LUL|jukes\md|34|16|1|3|3|20:3:3:19
#GJ20RJ8RP|arius67'|35|16|1|2|2|15:2:2:18
#GUQLGQL8J|BARSA|37|16|1|3|3|34:3:3:15
#GJLRURGC2|Cole|38|16|1|3|3|28:3:3:17
#8PR2Q2CJP|Ryan.|40|17|1|3|3|36:3:3:15
""", False, True),

("419172478","12/4/26","KONSEY","30v30","""
#QL8CV0P0|gen|1|19|1|3|3|1:3:3:19
#QY99LUG8Q|Masterp;)|2|18|1|3|3|2:3:3:19
#G0VGRUCC|SwiftyKinja|5|18|1|3|3|3:3:3:19
#209J8J0RL|Big Steppa|6|18|1|3|3|4:3:3:19
#UYLPYCPR|THÒR|7|18|1|3|3|23:3:3:16
#GV80Y9L0Y|studkiller|8|18|1|3|3|8:3:3:18
#L9JGLLYQ|Mason|9|18|1|3|3|9:3:3:18
#82G8C2YJ9|Slime|12|17|1|3|3|10:3:3:18
#RQCJR8JV|SurgeGold|13|17|1|3|3|12:3:3:18
#QPLCGG9CR|St.Markus|15|17|1|3|3|13:3:3:18
#Q8JRG00PP|Dubnation|16|17|1|3|3|14:3:3:19
#GV088PV02|roham|17|17|1|3|3|15:3:3:18
#PGLV2YQC|Kizaru|18|17|1|3|3|16:3:3:18
#QGGUGUQ98|Clasher JD|20|17|1|3|3|17:3:3:17
#GRRYCUJP8|crimpo|21|16|1|3|3|18:3:3:17
#2PLCQ0RCL|josh|22|16|1|3|3|21:3:3:16
#PYC8PLU8|#AgentKush007|23|16|1|3|3|19:3:3:17
#YVCJC0VCQ|Marrow|24|16|1|3|3|34:3:3:16
#9QRRRQQG9|perfectguy10104|25|16|1|3|3|22:3:3:16
#LV29URQLP|tiger king|26|16|1|3|3|24:3:3:16
#YGQLQ0202|Ollie|27|16|1|3|3|37:3:3:11
#2J9GYQRYC|Jac|29|16|1|3|3|25:3:3:16
#22RQ0QRRL|FIGHTER|30|16|1|3|3|28:3:3:15
#GR8R0R2P0|MAYKY|31|16|1|3|3|30:3:3:16
#Q2CRG9RR9|mothgilf1|32|16|1|3|3|31:3:3:16
#QR8LP8LUL|jukes\md|35|16|1|3|3|32:3:3:16
#GUQLGQL8J|BARSA|36|16|1|3|3|33:3:3:14
#GJ20RJ8RP|arius67'|37|16|1|3|3|7:3:3:18
#GJLRURGC2|Cole|39|16|1|3|3|35:3:3:14
#8PR2Q2CJP|Ryan.|40|17|1|3|3|20:3:3:17
""", False, True),

("319160253","12/3/26","Pak Army","30v30","""
#QL8CV0P0|gen|1|19|1|2|2|1:2:2:19
#QY99LUG8Q|Masterp;)|2|18|1|2|2|2:2:2:19
#G0VGRUCC|SwiftyKinja|5|18|1|2|2|3:2:2:19
#209J8J0RL|Big Steppa|6|18|1|3|3|5:3:3:18
#UYLPYCPR|THÒR|7|18|1|3|3|13:3:3:17
#GV80Y9L0Y|studkiller|8|18|1|2|2|9:2:2:17
#L9JGLLYQ|Mason|9|18|1|3|3|10:3:3:18
#82G8C2YJ9|Slime|12|17|1|3|3|12:3:3:17
#RQCJR8JV|SurgeGold|13|17|1|3|3|24:3:3:16
#QCU9UVCU|king ruf ruf|14|17|0|0|0|
#QPLCGG9CR|St.Markus|15|17|1|3|3|15:3:3:17
#Q8JRG00PP|Dubnation|16|17|1|3|3|31:3:3:15
#GV088PV02|roham|17|17|1|3|3|19:3:3:16
#PGLV2YQC|Kizaru|18|17|1|3|3|20:3:3:16
#QGGUGUQ98|Clasher JD|20|17|1|3|3|23:3:3:16
#GRRYCUJP8|crimpo|21|16|1|3|3|16:3:3:17
#2PLCQ0RCL|josh|22|16|1|3|3|25:3:3:16
#PYC8PLU8|#AgentKush007|23|16|1|3|3|26:3:3:16
#YVCJC0VCQ|Marrow|24|16|1|3|3|27:3:3:16
#YGQLQ0202|Ollie|26|16|1|3|3|28:3:3:16
#9QRRRQQG9|perfectguy10104|28|16|1|3|3|29:3:3:16
#LV29URQLP|tiger king|29|16|1|3|3|14:3:3:17
#2J9GYQRYC|Jac|30|16|1|3|3|32:3:3:15
#22RQ0QRRL|FIGHTER|31|16|1|3|3|34:3:3:15
#Q2CRG9RR9|mothgilf1|33|16|1|3|3|35:3:3:15
#GJ20RJ8RP|arius67'|36|16|1|3|3|7:3:3:18
#QR8LP8LUL|jukes\md|37|16|1|3|3|38:3:3:15
#8PR2Q2CJP|Ryan.|41|17|1|3|3|40:3:3:16
#GRGGPPQ8J|Pam from HR|42|15|0|0|0|
#QLYP90RPV|Ste|43|15|1|3|3|42:3:3:15
""", False, True),

("219155192","12/2/26","PASSİONİS6109©","30v30","""
#QL8CV0P0|gen|1|19|1|1|1|1:1:1:19
#QY99LUG8Q|Masterp;)|2|18|1|2|2|2:2:2:19
#G0VGRUCC|SwiftyKinja|5|18|1|3|3|4:3:3:19
#209J8J0RL|Big Steppa|6|18|1|1|1|5:1:1:19
#UYLPYCPR|THÒR|7|18|1|3|3|6:3:3:19
#GV80Y9L0Y|studkiller|8|18|1|1|1|7:1:1:19
#L9JGLLYQ|Mason|9|18|1|3|3|8:3:3:19
#82G8C2YJ9|Slime|12|17|1|3|3|9:3:3:19
#RQCJR8JV|SurgeGold|13|17|1|2|2|10:2:2:19
#QPLCGG9CR|St.Markus|15|17|1|2|2|11:2:2:19
#Q8JRG00PP|Dubnation|16|17|1|3|3|12:3:3:19
#GV088PV02|roham|17|17|1|2|2|13:2:2:19
#PGLV2YQC|Kizaru|18|17|1|2|2|14:2:2:19
#QGGUGUQ98|Clasher JD|20|17|1|0|0|15:0:0:19
#GRRYCUJP8|crimpo|21|16|1|3|3|16:3:3:19
#PYC8PLU8|#AgentKush007|22|16|1|2|2|18:2:2:19
#2PLCQ0RCL|josh|23|16|1|2|2|21:2:2:19
#YVCJC0VCQ|Marrow|24|16|1|2|2|22:2:2:19
#YGQLQ0202|Ollie|26|16|1|2|2|23:2:2:19
#9QRRRQQG9|perfectguy10104|28|16|1|2|2|25:2:2:18
#LV29URQLP|tiger king|29|16|1|2|2|26:2:2:18
#2J9GYQRYC|Jac|30|16|1|2|2|27:2:2:19
#22RQ0QRRL|FIGHTER|31|16|1|1|1|31:1:1:18
#Q2CRG9RR9|mothgilf1|33|16|1|3|3|30:3:3:18
#GJ20RJ8RP|arius67'|36|16|1|3|3|33:3:3:18
#QR8LP8LUL|jukes\md|37|16|1|2|2|34:2:2:18
#Q9JVR908R|mr.allan|40|16|0|0|0|
#8PR2Q2CJP|Ryan.|41|17|1|3|3|42:3:3:19
#GRGGPPQ8J|Pam from HR|42|15|1|2|2|44:2:2:18
#QLYP90RPV|Ste|43|15|1|2|2|45:2:2:18
""", False, True),

("1129221422","11/29/26","ذئاب القمر","25v25","""
#QL8CV0P0|gen|1|19|2|6|6|1:3:3:19,5:3:3:18
#QY99LUG8Q|Masterp;)|2|18|2|5|1|22:3:1:15,2:2:0:19
#G0VGRUCC|SwiftyKinja|3|18|2|6|6|2:3:3:19,4:3:3:18
#GV80Y9L0Y|studkiller|4|18|2|6|3|3:3:3:18,1:3:0:19
#RQCJR8JV|SurgeGold|5|17|0|0|0|
#Q8JRG00PP|Dubnation|6|17|2|4|0|12:2:0:16,1:2:0:19
#GV088PV02|roham|7|17|2|6|6|16:3:3:16,18:3:3:16
#PGLV2YQC|Kizaru|8|17|2|5|0|8:2:0:17,9:3:0:17
#GRRYCUJP8|crimpo|9|16|2|6|1|9:3:1:17,1:3:0:19
#PYC8PLU8|#AgentKush007|10|16|2|6|6|8:3:3:17,6:3:3:18
#2PLCQ0RCL|josh|11|16|2|6|6|11:3:3:16,13:3:3:16
#LV29URQLP|tiger king|12|16|2|6|0|7:3:0:18,9:3:0:17
#2J9GYQRYC|Jac|13|16|2|6|0|25:3:0:13,24:3:0:16
#9QRRRQQG9|perfectguy10104|14|16|2|6|6|15:3:3:16,17:3:3:16
#22RQ0QRRL|FIGHTER|15|16|2|4|0|2:2:0:19,4:2:0:18
#QGGUGUQ98|Clasher JD|16|17|2|6|6|19:3:3:15,21:3:3:15
#GJ92CG9VL|Mr.Joshi|17|16|0|0|0|
#GJ20RJ8RP|arius67'|18|16|2|6|6|10:3:3:17,7:3:3:18
#QR8LP8LUL|jukes\md|19|16|2|6|6|20:3:3:17,14:3:3:16
#Q9JVR908R|mr.allan|20|16|0|0|0|
#8PR2Q2CJP|Ryan.|21|17|2|5|5|9:2:2:17,12:3:3:16
#GRGGPPQ8J|Pam from HR|22|15|1|2|0|21:2:0:15
#QLYP90RPV|Ste|23|15|2|6|6|23:3:3:16,24:3:3:16
#Y2G8CC09Q|jash|24|15|0|0|0|
#V2CC2RRP|-13lackHawk-|25|13|2|5|5|25:3:3:13,22:2:2:15
"""),

("1127200608","11/27/26","ThaWoodshed 2","25v25","""
#QL8CV0P0|gen|1|19|2|6|3|1:3:3:18,2:3:0:18
#QY99LUG8Q|Masterp;)|2|18|2|5|1|24:3:1:14,1:2:0:18
#G0VGRUCC|SwiftyKinja|3|18|2|6|4|5:3:1:18,21:3:3:15
#209J8J0RL|Big Steppa|4|18|0|0|0|
#UYLPYCPR|THÒR|5|18|0|0|0|
#GV80Y9L0Y|studkiller|6|18|2|6|6|6:3:3:17,4:3:3:18
#RQCJR8JV|SurgeGold|7|17|2|5|0|1:2:0:18,2:3:0:18
#Q8JRG00PP|Dubnation|8|17|2|5|3|2:2:2:18,22:3:1:15
#GV088PV02|roham|9|17|2|6|4|3:3:3:18,2:3:1:18
#PGLV2YQC|Kizaru|10|17|2|6|6|10:3:3:16,12:3:3:17
#GRRYCUJP8|crimpo|11|16|2|6|0|2:3:0:18,1:3:0:18
#QGGUGUQ98|Clasher JD|12|17|2|6|6|9:3:3:16,7:3:3:17
#PYC8PLU8|#AgentKush007|13|16|2|6|6|13:3:3:17,8:3:3:17
#2PLCQ0RCL|josh|14|16|2|6|6|14:3:3:16,15:3:3:17
#9QRRRQQG9|perfectguy10104|15|16|2|5|5|17:3:3:17,5:2:2:18
#22RQ0QRRL|FIGHTER|16|16|2|3|0|1:2:0:18,2:1:0:18
#GJ20RJ8RP|arius67'|17|16|1|3|3|11:3:3:16
#QR8LP8LUL|jukes\md|18|16|0|0|0|
#GJLRURGC2|Cole|19|16|2|6|6|16:3:3:16,18:3:3:16
#8PR2Q2CJP|Ryan.|20|17|2|6|6|20:3:3:15,19:3:3:15
#Q9JVR908R|mr.allan|21|16|2|6|0|25:3:0:13,13:3:0:17
#GRGGPPQ8J|Pam from HR|22|15|2|5|0|23:3:0:14,22:2:0:15
#QLYP90RPV|Ste|23|15|2|5|5|23:3:3:14,22:2:2:15
#Y2G8CC09Q|jash|24|15|0|0|0|
#V2CC2RRP|-13lackHawk-|25|13|2|5|5|25:3:3:13,24:2:2:14
"""),

("1125200846","11/25/26","Oblivion","30v30","""
#QL8CV0P0|gen|1|19|2|6|4|1:3:3:18,5:3:1:17
#QY99LUG8Q|Masterp;)|2|18|2|4|4|6:2:2:17,7:2:2:17
#G0VGRUCC|SwiftyKinja|3|18|2|6|4|4:3:3:17,2:3:1:19
#209J8J0RL|Big Steppa|4|18|2|6|4|14:3:1:16,20:3:3:16
#UYLPYCPR|THÒR|5|18|0|0|0|
#99P9VPUY|SWAG-YOLO|6|18|0|0|0|
#GV80Y9L0Y|studkiller|7|17|0|0|0|
#RQCJR8JV|SurgeGold|8|17|0|0|0|
#QPLCGG9CR|St.Markus|9|17|2|6|6|19:3:3:16,22:3:3:16
#Q8JRG00PP|Dubnation|10|17|2|5|5|3:3:3:18,2:2:2:19
#PGLV2YQC|Kizaru|11|17|2|6|4|11:3:3:17,23:3:1:16
#GRRYCUJP8|crimpo|12|16|2|6|2|6:3:1:17,7:3:1:17
#QGGUGUQ98|Clasher JD|13|16|2|5|5|12:3:3:17,5:2:2:17
#PYC8PLU8|#AgentKush007|14|16|2|6|6|13:3:3:17,9:3:3:17
#2PLCQ0RCL|josh|15|16|2|5|5|14:2:2:16,15:3:3:16
#LV29URQLP|tiger king|16|16|1|1|1|10:1:1:17
#9QRRRQQG9|perfectguy10104|17|16|2|6|3|17:3:1:16,10:3:2:17
#2J9GYQRYC|Jac|18|16|0|0|0|
#22RQ0QRRL|FIGHTER|19|16|2|5|5|17:2:2:16,18:3:3:16
#GR8R0R2P0|MAYKY|20|16|0|0|0|
#GJ20RJ8RP|arius67'|21|16|2|6|6|8:3:3:17,16:3:3:16
#GUQLGQL8J|BARSA|22|16|0|0|0|
#QR8LP8LUL|jukes\md|23|16|2|6|6|30:3:3:17,27:3:3:16
#Q9JVR908R|mr.allan|24|16|2|6|4|28:3:1:16,21:3:3:16
#8PR2Q2CJP|Ryan.|25|17|2|5|5|25:3:3:16,24:2:2:16
#GJLRURGC2|Cole|26|16|2|5|5|26:3:3:16,23:2:2:16
#GRGGPPQ8J|Pam from HR|27|15|2|5|3|28:2:2:16,29:3:1:16
#QLYP90RPV|Ste|28|15|0|0|0|
#Y2G8CC09Q|jash|29|15|0|0|0|
#V2CC2RRP|-13lackHawk-|30|13|2|2|2|29:2:2:16,30:0:0:17
"""),

("1123201408","11/23/26","TITANES","25v25","""
#9RQURV0UQ|•KAILAN•|1|19|2|5|5|1:2:2:19,2:3:3:19
#QL8CV0P0|gen|2|19|2|6|4|3:3:3:18,1:3:1:19
#QY99LUG8Q|Masterp;)|3|18|2|6|6|8:3:3:17,10:3:3:17
#G0VGRUCC|SwiftyKinja|4|18|2|6|6|4:3:3:18,5:3:3:18
#UYLPYCPR|THÒR|5|18|2|6|6|22:3:3:16,24:3:3:15
#RQCJR8JV|SurgeGold|6|17|0|0|0|
#QCU9UVCU|king ruf ruf|7|17|0|0|0|
#Q8JRG00PP|Dubnation|8|17|2|6|3|12:3:3:17,5:3:0:18
#PGLV2YQC|Kizaru|9|17|2|6|6|9:3:3:17,17:3:3:16
#GRRYCUJP8|crimpo|10|16|2|5|0|2:3:0:19,1:2:0:19
#QGGUGUQ98|Clasher JD|11|16|2|6|6|14:3:3:17,13:3:3:17
#PYC8PLU8|#AgentKush007|12|16|2|5|3|11:3:3:17,5:2:0:18
#2PLCQ0RCL|josh|13|16|2|6|4|16:3:3:16,18:3:1:16
#LV29URQLP|tiger king|14|16|2|6|6|19:3:3:16,21:3:3:16
#9QRRRQQG9|perfectguy10104|15|16|1|3|3|15:3:3:16
#22RQ0QRRL|FIGHTER|16|16|2|3|0|2:2:0:19,7:1:0:17
#GJ20RJ8RP|arius67'|17|16|2|6|6|6:3:3:17,7:3:3:17
#QR8LP8LUL|jukes\md|18|16|2|3|0|12:1:0:17,11:2:0:17
#8PR2Q2CJP|Ryan.|19|17|0|0|0|
#GJLRURGC2|Cole|20|16|2|5|5|20:3:3:16,18:2:2:16
#8L9J0R2QJ|SWAGMUFFIN90|21|15|0|0|0|
#QLYP90RPV|Ste|22|15|2|4|2|25:2:2:15,15:2:0:16
#GRGGPPQ8J|Pam from HR|23|15|2|5|3|23:3:3:16,21:2:0:16
#Y2G8CC09Q|jash|24|15|1|3|1|25:3:1:15
#V2CC2RRP|-13lackHawk-|25|13|1|2|0|25:2:0:15
"""),

("1121173327","11/21/26","Abyssal Guard","20v20","""
#QL8CV0P0|gen|1|19|2|4|1|1:1:1:19,2:3:0:18
#QY99LUG8Q|Masterp;)|2|18|1|2|1|1:2:1:19
#G0VGRUCC|SwiftyKinja|3|18|2|6|6|2:3:3:18,3:3:3:17
#UYLPYCPR|THÒR|4|18|2|6|3|7:3:2:18,1:3:1:19
#PGLV2YQC|Kizaru|5|17|2|6|5|5:3:2:17,15:3:3:16
#Q8JRG00PP|Dubnation|6|17|2|5|5|4:3:3:18,6:2:2:17
#GRRYCUJP8|crimpo|7|16|2|6|1|6:3:1:17,1:3:0:19
#QGGUGUQ98|Clasher JD|8|16|2|4|4|8:3:3:16,5:1:1:17
#8PR2Q2CJP|Ryan.|9|16|2|6|6|9:3:3:16,11:3:3:16
#9QRRRQQG9|perfectguy10104|10|16|2|5|3|10:3:3:16,3:2:0:17
#22RQ0QRRL|FIGHTER|11|16|2|4|2|12:3:1:16,7:1:1:18
#Q2CRG9RR9|mothgilf1|12|16|2|4|4|12:2:2:16,17:2:2:15
#GJ92CG9VL|Mr.Joshi|13|16|0|0|0|
#GJ20RJ8RP|arius67'|14|16|2|3|0|2:2:0:18,1:1:0:19
#QR8LP8LUL|jukes\md|15|16|2|6|6|16:3:3:16,13:3:3:17
#GJLRURGC2|Cole|16|16|2|6|6|14:3:3:17,18:3:3:16
#8L9J0R2QJ|SWAGMUFFIN90|17|15|0|0|0|
#GRGGPPQ8J|Pam from HR|18|15|2|5|0|18:3:0:16,19:2:0:15
#Y2G8CC09Q|jash|19|15|2|6|4|19:3:3:15,17:3:1:15
#V2CC2RRP|-13lackHawk-|20|13|1|3|3|20:3:3:14
"""),

("1119160822","11/19/26","KERINCI VALBOY","20v20","""
#QL8CV0P0|gen|1|19|2|4|3|1:1:0:19,2:3:3:19
#QY99LUG8Q|Masterp;)|2|18|2|5|3|1:2:0:19,13:3:3:16
#G0VGRUCC|SwiftyKinja|3|18|2|5|5|1:2:2:19,3:3:3:18
#GV80Y9L0Y|studkiller|4|17|0|0|0|
#RQCJR8JV|SurgeGold|5|17|2|4|0|1:2:0:19,2:2:0:19
#GV088PV02|roham|6|17|2|5|3|6:3:3:18,1:2:0:19
#PGLV2YQC|Kizaru|7|17|1|3|3|7:3:3:17
#Q8JRG00PP|Dubnation|8|17|2|6|0|13:3:0:16,16:3:0:18
#GRRYCUJP8|crimpo|9|16|2|4|3|4:3:3:17,1:1:0:19
#QGGUGUQ98|Clasher JD|10|16|2|5|5|10:3:3:16,5:2:2:17
#8PR2Q2CJP|Ryan.|11|16|2|6|6|11:3:3:16,9:3:3:16
#9QRRRQQG9|perfectguy10104|12|16|2|6|4|12:3:3:16,5:3:1:17
#Q2CRG9RR9|mothgilf1|13|16|2|6|6|14:3:3:16,18:3:3:15
#22RQ0QRRL|FIGHTER|14|16|2|3|0|1:2:0:19,2:1:0:19
#GJ20RJ8RP|arius67'|15|16|2|5|3|8:3:3:16,1:2:0:19
#QR8LP8LUL|jukes\md|16|16|2|6|6|16:3:3:18,19:3:3:16
#GJLRURGC2|Cole|17|16|2|6|6|17:3:3:16,15:3:3:16
#QLYP90RPV|Ste|18|15|2|5|3|20:3:3:13,11:2:0:16
#Y2G8CC09Q|jash|19|15|1|1|0|1:1:0:19
#V2CC2RRP|-13lackHawk-|20|13|2|6|0|20:3:0:13,19:3:0:16
"""),

("1117154138","11/17/26","ابطال العراق","20v20","""
#QL8CV0P0|gen|1|19|2|6|6|4:3:3:17,5:3:3:17
#G0VGRUCC|SwiftyKinja|2|18|2|6|6|2:3:3:18,1:3:3:19
#UYLPYCPR|THÒR|3|18|0|0|0|
#G9C89L0CR|aaron88|4|18|2|5|5|20:2:2:14,19:3:3:16
#99P9VPUY|SWAG-YOLO|5|18|0|0|0|
#RQCJR8JV|SurgeGold|6|17|1|2|0|1:2:0:19
#GV088PV02|roham|7|17|2|6|6|7:3:3:17,3:3:3:18
#PGLV2YQC|Kizaru|8|17|2|4|4|8:1:1:16,11:3:3:16
#GRRYCUJP8|crimpo|9|16|2|6|3|8:3:2:16,17:3:1:15
#QGGUGUQ98|Clasher JD|10|16|2|6|6|9:3:3:16,10:3:3:16
#LV29URQLP|tiger king|11|16|0|0|0|
#8PR2Q2CJP|Ryan.|12|16|2|6|6|13:3:3:16,12:3:3:16
#22RQ0QRRL|FIGHTER|13|16|1|3|1|18:3:1:15
#GJ20RJ8RP|arius67'|14|16|2|6|6|14:3:3:17,6:3:3:17
#QR8LP8LUL|jukes\md|15|16|2|4|4|17:2:2:15,18:2:2:15
#GJLRURGC2|Cole|16|16|2|6|6|15:3:3:16,16:3:3:15
#GRGGPPQ8J|Pam from HR|17|15|2|5|0|18:2:0:15,17:3:0:15
#QLYP90RPV|Ste|18|15|2|5|1|20:3:1:14,18:2:0:15
#Y2G8CC09Q|jash|19|15|0|0|0|
#V2CC2RRP|-13lackHawk-|20|13|2|3|0|19:2:0:16,20:1:0:14
"""),

("1114163847","11/14/26","Blue sky#","15v15","""
#QU9J0RYY8|Tupac|1|18|2|2|0|1:1:0:18,2:1:0:18
#G0VGRUCC|SwiftyKinja|2|18|2|4|4|8:1:1:16,9:3:3:16
#99P9VPUY|SWAG-YOLO|3|18|2|5|5|1:2:2:18,2:3:3:18
#GV80Y9L0Y|studkiller|4|17|2|6|6|4:3:3:17,5:3:3:17
#GV088PV02|roham|5|17|2|6|1|1:3:1:18,3:3:0:18
#PGLV2YQC|Kizaru|6|17|2|6|5|6:3:3:17,8:3:2:16
#QGGUGUQ98|Clasher JD|7|16|2|6|6|10:3:3:16,11:3:3:16
#GRRYCUJP8|crimpo|8|16|2|6|6|3:3:3:18,7:3:3:17
#Q8JRG00PP|Dubnation|9|17|2|5|0|11:2:0:16,10:3:0:16
#LV29URQLP|tiger king|10|16|2|3|0|4:1:0:17,7:2:0:17
#22RQ0QRRL|FIGHTER|11|16|2|1|0|1:0:0:18,8:1:0:16
#GJ20RJ8RP|arius67'|12|16|2|6|0|4:3:0:17,2:3:0:18
#QR8LP8LUL|jukes\md|13|16|2|6|5|15:3:2:15,12:3:3:17
#Y2G8CC09Q|jash|14|15|2|6|6|14:3:3:16,13:3:3:15
#V2CC2RRP|-13lackHawk-|15|13|1|1|1|15:1:1:15
"""),

("1111162031","11/11/26","Cenas Fortes","20v20","""
#QY99LUG8Q|Masterp;)|1|18|2|3|3|1:2:2:18,3:1:1:17
#G0VGRUCC|SwiftyKinja|2|18|2|6|4|2:3:3:18,1:3:1:18
#99P9VPUY|SWAG-YOLO|3|18|2|6|5|3:3:2:17,4:3:3:17
#GV088PV02|roham|4|17|2|4|1|13:2:1:16,20:2:0:15
#YLGQ20LP8|Brodie|5|17|0|0|0|
#GRRYCUJP8|crimpo|6|16|2|6|6|8:3:3:16,10:3:3:16
#Q8JRG00PP|Dubnation|7|17|2|6|5|7:3:3:16,9:3:2:16
#YVCJC0VCQ|Marrow|8|16|0|0|0|
#22RQ0QRRL|FIGHTER|9|16|2|4|4|11:3:3:16,9:1:1:16
#2J9GYQRYC|Jac|10|16|0|0|0|
#LV29URQLP|tiger king|11|16|2|5|5|12:3:3:16,14:2:2:17
#9QRRRQQG9|perfectguy10104|12|16|2|6|2|13:3:1:16,15:3:1:16
#GJ92CG9VL|Mr.Joshi|13|16|2|4|2|18:3:1:15,13:1:1:16
#QR8LP8LUL|jukes\md|14|16|2|6|6|17:3:3:16,19:3:3:15
#GJ20RJ8RP|arius67'|15|16|2|6|6|5:3:3:17,6:3:3:16
#GJLRURGC2|Cole|16|16|2|5|5|15:2:2:16,16:3:3:15
#GRGGPPQ8J|Pam from HR|17|15|0|0|0|
#8L9J0R2QJ|SWAGMUFFIN90|18|15|2|1|0|14:1:0:17,1:0:0:18
#QLYP90RPV|Ste|19|15|2|4|4|20:2:2:15,18:2:2:15
#Y2G8CC09Q|jash|20|15|2|5|1|20:3:1:15,15:2:0:16
"""),

("818204186","11/8/26","Amigos Spider","15v15","""
#QU9J0RYY8|Tupac|6|18|1|2|2|3:2:2:18
#99P9VPUY|SWAG-YOLO|9|18|1|2|2|4:2:2:18
#GV80Y9L0Y|studkiller|10|17|1|3|3|6:3:3:18
#G0VGRUCC|SwiftyKinja|11|17|1|2|2|7:2:2:18
#L9JGLLYQ|Mason|12|18|1|2|2|8:2:2:18
#RQCJR8JV|SurgeGold|17|17|1|3|3|12:3:3:18
#GV088PV02|roham|20|17|1|3|3|13:3:3:18
#QGGUGUQ98|Clasher JD|22|16|1|2|2|14:2:2:18
#GRRYCUJP8|crimpo|25|16|1|2|2|19:2:2:18
#22RQ0QRRL|FIGHTER|29|16|1|2|2|21:2:2:18
#LV29URQLP|tiger king|32|16|1|2|2|25:2:2:18
#9QRRRQQG9|perfectguy10104|34|16|1|2|2|26:2:2:18
#PYC8PLU8|#AgentKush007|35|16|1|2|2|27:2:2:18
#QR8LP8LUL|jukes\md|36|16|1|2|2|28:2:2:18
#GJ20RJ8RP|arius67'|38|16|1|3|3|43:3:3:17
""", False, True),

("718183364","11/7/26","Chômage Of Clan","15v15","""
#QU9J0RYY8|Tupac|6|18|1|3|3|1:3:3:18
#99P9VPUY|SWAG-YOLO|9|18|1|2|2|2:2:2:18
#GV80Y9L0Y|studkiller|10|17|1|2|2|3:2:2:18
#G0VGRUCC|SwiftyKinja|11|17|1|2|2|4:2:2:18
#L9JGLLYQ|Mason|12|17|1|3|3|5:3:3:18
#RQCJR8JV|SurgeGold|16|17|1|1|1|6:1:1:18
#GV088PV02|roham|20|17|1|3|3|7:3:3:18
#QGGUGUQ98|Clasher JD|22|16|1|2|2|8:2:2:18
#GRRYCUJP8|crimpo|25|16|1|3|3|9:3:3:18
#22RQ0QRRL|FIGHTER|29|16|1|2|2|10:2:2:18
#LV29URQLP|tiger king|32|16|1|3|3|11:3:3:17
#9QRRRQQG9|perfectguy10104|34|16|1|2|2|12:2:2:17
#QR8LP8LUL|jukes\md|35|16|1|3|3|18:3:3:13
#PYC8PLU8|#AgentKush007|36|16|1|3|3|14:3:3:16
#GJ20RJ8RP|arius67'|38|15|1|1|1|13:1:1:17
""", False, True),

("618181891","11/6/26","MUPOEN GZ","15v15","""
#QY99LUG8Q|Masterp;)|1|18|1|1|1|4:1:1:18
#QU9J0RYY8|Tupac|6|18|1|2|2|2:2:2:18
#99P9VPUY|SWAG-YOLO|9|18|1|3|3|3:3:3:18
#GV80Y9L0Y|studkiller|10|17|1|3|3|6:3:3:18
#G0VGRUCC|SwiftyKinja|11|17|1|1|1|5:1:1:18
#L9JGLLYQ|Mason|12|17|1|2|2|1:2:2:18
#RQCJR8JV|SurgeGold|16|17|1|3|3|7:3:3:18
#GV088PV02|roham|20|17|1|3|3|8:3:3:18
#YLGQ20LP8|Brodie|21|17|1|2|2|9:2:2:18
#GRRYCUJP8|crimpo|24|16|1|3|3|10:3:3:18
#22RQ0QRRL|FIGHTER|29|16|1|2|2|11:2:2:18
#LV29URQLP|tiger king|30|16|1|3|3|13:3:3:18
#9QRRRQQG9|perfectguy10104|34|16|1|2|2|14:2:2:17
#QR8LP8LUL|jukes\md|36|16|1|2|2|21:2:2:18
#GJ20RJ8RP|arius67'|38|15|1|3|3|23:3:3:17
""", False, True),

("518154421","11/5/26","LOYAL CLASHERS","15v15","""
#QY99LUG8Q|Masterp;)|1|18|1|2|2|10:2:2:18
#GRCQGPVGC|BODYITTHEN!|5|18|1|1|1|4:1:1:18
#QU9J0RYY8|Tupac|6|18|1|3|3|5:3:3:18
#99P9VPUY|SWAG-YOLO|9|18|1|3|3|6:3:3:18
#G0VGRUCC|SwiftyKinja|10|17|1|2|2|9:2:2:18
#L9JGLLYQ|Mason|12|17|1|3|3|3:3:3:18
#YLGQ20LP8|Brodie|20|17|1|1|1|16:1:1:18
#GV088PV02|roham|21|17|1|3|3|18:3:3:18
#GRRYCUJP8|crimpo|24|16|1|1|1|21:1:1:18
#PGLV2YQC|Kizaru|25|16|1|2|2|23:2:2:18
#Q8JRG00PP|Dubnation|27|17|1|2|2|24:2:2:18
#22RQ0QRRL|FIGHTER|32|16|1|2|2|31:2:2:17
#9QRRRQQG9|perfectguy10104|34|16|1|1|1|32:1:1:17
#QR8LP8LUL|jukes\md|36|16|1|3|3|35:3:3:17
#GJ20RJ8RP|arius67'|37|15|1|3|3|37:3:3:16
""", False, True),

("418130566","11/4/26","Home","15v15","""
#QY99LUG8Q|Masterp;)|1|18|1|2|2|7:2:2:18
#QL8CV0P0|gen|3|18|1|2|2|2:2:2:18
#QU9J0RYY8|Tupac|6|18|1|3|3|3:3:3:18
#99P9VPUY|SWAG-YOLO|9|18|1|3|3|4:3:3:18
#G0VGRUCC|SwiftyKinja|10|17|1|2|2|5:2:2:18
#GV80Y9L0Y|studkiller|11|17|1|2|2|6:2:2:18
#L9JGLLYQ|Mason|12|17|1|3|3|1:3:3:18
#82G8C2YJ9|Slime|14|17|1|2|2|8:2:2:18
#YLGQ20LP8|Brodie|20|17|1|1|1|10:1:1:18
#GV088PV02|roham|21|17|1|3|3|11:3:3:18
#PGLV2YQC|Kizaru|25|16|1|2|2|13:2:2:18
#Q8JRG00PP|Dubnation|27|17|1|3|3|15:3:3:17
#9QRRRQQG9|perfectguy10104|34|16|1|2|2|16:2:2:17
#QR8LP8LUL|jukes\md|36|16|1|2|2|20:2:2:18
#GJ20RJ8RP|arius67'|37|15|1|2|2|21:2:2:17
""", False, True),

("417480266","11/4/26","Home","15v15","""
#QY99LUG8Q|Masterp;)|1|18|0|0|0|
#QL8CV0P0|gen|3|18|0|0|0|
#QU9J0RYY8|Tupac|6|18|0|0|0|
#99P9VPUY|SWAG-YOLO|9|18|0|0|0|
#G0VGRUCC|SwiftyKinja|10|17|0|0|0|
#GV80Y9L0Y|studkiller|11|17|0|0|0|
#L9JGLLYQ|Mason|12|17|0|0|0|
#82G8C2YJ9|Slime|14|17|0|0|0|
#YLGQ20LP8|Brodie|20|17|0|0|0|
#GV088PV02|roham|21|17|0|0|0|
#PGLV2YQC|Kizaru|25|16|0|0|0|
#Q8JRG00PP|Dubnation|27|17|0|0|0|
#9QRRRQQG9|perfectguy10104|34|16|0|0|0|
#QR8LP8LUL|jukes\md|36|16|0|0|0|
#GJ20RJ8RP|arius67'|37|15|0|0|0|
""", True, True),

("317292779","11/3/26","lord ofthe clan","15v15","""
#QY99LUG8Q|Masterp;)|1|18|1|2|2|8:2:2:18
#QL8CV0P0|gen|3|18|1|3|3|2:3:3:18
#QU9J0RYY8|Tupac|6|18|1|3|3|3:3:3:18
#99P9VPUY|SWAG-YOLO|9|18|1|3|3|4:3:3:18
#G0VGRUCC|SwiftyKinja|10|17|1|2|2|6:2:2:18
#GV80Y9L0Y|studkiller|11|17|1|1|1|7:1:1:18
#L9JGLLYQ|Mason|12|17|1|3|3|1:3:3:18
#82G8C2YJ9|Slime|14|17|0|0|0|
#GV088PV02|roham|19|17|1|3|3|10:3:3:18
#YLGQ20LP8|Brodie|20|17|1|2|2|12:2:2:18
#PGLV2YQC|Kizaru|25|16|1|3|3|13:3:3:17
#9QRRRQQG9|perfectguy10104|34|16|1|2|2|14:2:2:18
#QR8LP8LUL|jukes\md|36|16|1|3|3|18:3:3:18
#GJ20RJ8RP|arius67'|37|15|1|3|3|24:3:3:18
#GJLRURGC2|Cole|38|15|1|3|3|25:3:3:18
""", False, True),

("217291972","11/2/26","Jr Warwolves 2","15v15","""
#QY99LUG8Q|Masterp;)|1|18|1|1|1|7:1:1:18
#QL8CV0P0|gen|3|18|1|3|3|2:3:3:18
#QU9J0RYY8|Tupac|6|18|1|3|3|3:3:3:18
#99P9VPUY|SWAG-YOLO|9|18|1|3|3|4:3:3:18
#G0VGRUCC|SwiftyKinja|10|17|1|1|1|5:1:1:18
#GV80Y9L0Y|studkiller|11|17|1|3|3|6:3:3:18
#L9JGLLYQ|Mason|12|17|1|2|2|1:2:2:18
#82G8C2YJ9|Slime|14|17|1|1|1|9:1:1:18
#GV088PV02|roham|19|17|1|3|3|11:3:3:18
#PGLV2YQC|Kizaru|24|16|1|2|2|12:2:2:18
#YLGQ20LP8|Brodie|25|17|1|2|2|13:2:2:18
#9QRRRQQG9|perfectguy10104|33|16|1|2|2|16:2:2:18
#QR8LP8LUL|jukes\md|36|16|1|3|3|15:3:3:18
#GJ20RJ8RP|arius67'|37|15|1|2|2|17:2:2:18
#GJLRURGC2|Cole|38|15|1|3|3|19:3:3:17
""", False, True),

("1029043913","10/29/26","COSMIC REIGN♾️","30v30","""
#QY99LUG8Q|Masterp;)|1|18|2|4|2|2:2:0:18,21:2:2:15
#QL8CV0P0|gen|2|18|2|4|3|2:1:0:18,1:3:3:18
#QU9J0RYY8|Tupac|3|18|2|6|4|4:3:3:18,2:3:1:18
#G0VGRUCC|SwiftyKinja|4|17|2|3|3|5:2:2:17,6:1:1:17
#99P9VPUY|SWAG-YOLO|5|18|2|6|4|21:3:1:15,23:3:3:15
#GV80Y9L0Y|studkiller|6|17|2|5|0|1:2:0:18,2:3:0:18
#L9JGLLYQ|Mason|7|17|2|4|0|1:2:0:18,2:2:0:18
#R00L0CY9C|MiniPekka|8|17|2|6|2|25:3:1:15,30:3:1:14
#QGGUGUQ98|Clasher JD|9|16|2|5|4|11:3:3:16,9:2:1:16
#YLGQ20LP8|Brodie|10|16|2|3|3|8:2:2:16,9:1:1:16
#GRRYCUJP8|crimpo|11|16|2|6|4|5:3:1:17,3:3:3:18
#PGLV2YQC|Kizaru|12|16|2|6|6|10:3:3:16,22:3:3:15
#PGV8GJULC|Robin2hood|13|16|2|6|6|12:3:3:16,7:3:3:16
#22RQ0QRRL|FIGHTER|14|16|2|6|4|13:3:3:16,8:3:1:16
#8PR2Q2CJP|Ryan.|15|16|2|6|6|24:3:3:16,28:3:3:15
#RQCJR8JV|SurgeGold|16|17|0|0|0|
#Q8JRG00PP|Dubnation|17|16|2|6|6|15:3:3:18,14:3:3:16
#GV088PV02|roham|18|16|2|6|5|18:3:3:16,6:3:2:17
#9QRRRQQG9|perfectguy10104|19|15|2|5|3|19:3:3:15,9:2:0:16
#PYC8PLU8|#AgentKush007|20|15|2|6|6|16:3:3:15,17:3:3:15
#LV29URQLP|tiger king|21|15|2|4|2|5:2:0:17,2:2:2:18
#QR8LP8LUL|jukes\md|22|15|2|5|5|20:3:3:15,25:2:2:15
#GJ20RJ8RP|arius67'|23|15|2|4|1|9:3:1:16,2:1:0:18
#YVCJC0VCQ|Marrow|24|15|2|5|0|24:2:0:16,30:3:0:14
#GRGGPPQ8J|Pam from HR|25|15|0|0|0|
#QLYP90RPV|Ste|26|15|0|0|0|
#Y2G8CC09Q|jash|27|15|2|6|6|27:3:3:15,26:3:3:15
#V2CC2RRP|-13lackHawk-|28|13|2|3|1|30:2:1:14,29:1:0:16
#G29JL9UYR|fL4mE|29|14|2|5|1|30:2:0:14,29:3:1:16
#282LUL20P|silent killer|30|12|2|3|3|29:2:2:16,30:1:1:14
"""),

("1027050500","10/27/26","Gladiators","35v35","""
#QY99LUG8Q|Masterp;)|1|18|2|6|6|24:3:3:15,25:3:3:15
#QL8CV0P0|gen|2|18|2|6|6|1:3:3:18,5:3:3:18
#QU9J0RYY8|Tupac|3|18|2|4|4|3:1:1:18,4:3:3:18
#UYLPYCPR|THÒR|4|18|0|0|0|
#209J8J0RL|Big Steppa|5|17|2|6|0|1:3:0:18,3:3:0:18
#G0VGRUCC|SwiftyKinja|6|17|2|5|5|6:2:2:17,7:3:3:16
#99P9VPUY|SWAG-YOLO|7|18|2|6|4|6:3:1:17,8:3:3:17
#GV80Y9L0Y|studkiller|8|17|2|5|0|1:3:0:18,2:2:0:18
#L9JGLLYQ|Mason|9|17|2|6|1|3:3:1:18,1:3:0:18
#R00L0CY9C|MiniPekka|10|17|2|6|3|9:3:3:16,1:3:0:18
#8J2V8998|DE1|11|16|0|0|0|
#QGGUGUQ98|Clasher JD|12|16|2|6|6|10:3:3:16,11:3:3:16
#YLGQ20LP8|Brodie|13|16|2|4|0|2:2:0:18,1:2:0:18
#GRRYCUJP8|crimpo|14|16|2|4|3|2:3:3:18,3:1:0:18
#PGLV2YQC|Kizaru|15|16|1|3|3|33:3:3:15
#PGV8GJULC|Robin2hood|16|16|2|6|4|14:3:1:16,19:3:3:16
#2J9GYQRYC|Jac|17|16|0|0|0|
#22RQ0QRRL|FIGHTER|18|16|2|6|6|12:3:3:16,13:3:3:17
#8PR2Q2CJP|Ryan.|19|16|2|6|5|30:3:3:15,32:3:2:16
#RQCJR8JV|SurgeGold|20|16|0|0|0|
#Q8JRG00PP|Dubnation|21|16|2|6|6|26:3:3:15,27:3:3:15
#GV088PV02|roham|22|16|2|4|3|22:3:3:16,1:1:0:18
#GJ92CG9VL|Mr.Joshi|23|15|0|0|0|
#9QRRRQQG9|perfectguy10104|24|15|2|5|5|23:3:3:15,14:2:2:16
#LV29URQLP|tiger king|25|15|2|6|6|20:3:3:16,21:3:3:15
#QR8LP8LUL|jukes\md|26|15|2|6|6|17:3:3:16,18:3:3:16
#GJ20RJ8RP|arius67'|27|15|2|6|6|15:3:3:16,16:3:3:16
#GJLRURGC2|Cole|28|15|2|5|4|28:3:3:15,3:2:1:18
#YVCJC0VCQ|Marrow|29|15|2|5|3|29:3:3:15,1:2:0:18
#8L9J0R2QJ|SWAGMUFFIN90|30|15|0|0|0|
#GRGGPPQ8J|Pam from HR|31|15|2|5|3|31:3:3:15,14:2:0:16
#QLYP90RPV|Ste|32|15|2|6|0|31:3:0:15,18:3:0:16
#Y2G8CC09Q|jash|33|15|1|3|1|34:3:1:15
#V2CC2RRP|-13lackHawk-|34|13|2|5|3|35:3:1:16,34:2:2:15
#282LUL20P|silent killer|35|11|2|3|3|35:2:2:16,32:1:1:16
"""),

("1025051354","10/25/26","Bandung","35v35","""
#QY99LUG8Q|Masterp;)|1|18|2|4|0|3:2:0:18,9:2:0:18
#GQJUGLQRQ|stage6yo|2|18|2|3|0|3:2:0:18,1:1:0:18
#QL8CV0P0|gen|3|18|2|3|3|3:2:2:18,2:1:1:18
#QU9J0RYY8|Tupac|4|18|2|4|3|4:3:3:18,2:1:0:18
#209J8J0RL|Big Steppa|5|17|2|2|0|3:2:0:18,1:0:0:18
#G0VGRUCC|SwiftyKinja|6|17|2|5|5|6:3:3:18,5:2:2:18
#99P9VPUY|SWAG-YOLO|7|18|2|6|4|5:3:1:18,7:3:3:18
#GV80Y9L0Y|studkiller|8|17|2|6|6|10:3:3:17,15:3:3:16
#L9JGLLYQ|Mason|9|17|2|5|3|3:2:0:18,1:3:3:18
#R00L0CY9C|MiniPekka|10|17|2|5|1|9:3:1:18,3:2:0:18
#8J2V8998|DE1|11|16|1|2|0|3:2:0:18
#QGGUGUQ98|Clasher JD|12|16|2|5|5|12:3:3:16,11:2:2:16
#YLGQ20LP8|Brodie|13|16|0|0|0|
#GRRYCUJP8|crimpo|14|16|2|6|6|14:3:3:16,8:3:3:18
#GV088PV02|roham|15|16|2|6|6|18:3:3:17,19:3:3:16
#PGLV2YQC|Kizaru|16|16|2|6|6|28:3:3:15,29:3:3:15
#PGV8GJULC|Robin2hood|17|16|2|5|5|17:2:2:16,20:3:3:15
#2J9GYQRYC|Jac|18|16|0|0|0|
#22RQ0QRRL|FIGHTER|19|16|2|6|4|11:3:1:16,13:3:3:16
#8PR2Q2CJP|Ryan.|20|16|2|6|6|21:3:3:15,22:3:3:15
#Q8JRG00PP|Dubnation|21|16|2|6|4|24:3:1:15,30:3:3:15
#GJ92CG9VL|Mr.Joshi|22|15|0|0|0|
#9QRRRQQG9|perfectguy10104|23|15|2|5|5|24:2:2:15,16:3:3:16
#LV29URQLP|tiger king|24|15|2|6|6|23:3:3:16,25:3:3:15
#QR8LP8LUL|jukes\md|25|15|2|6|3|33:3:1:18,34:3:2:16
#GJ20RJ8RP|arius67'|26|15|2|5|4|9:2:2:18,2:3:2:18
#GJLRURGC2|Cole|27|15|2|6|6|27:3:3:15,26:3:3:15
#YVCJC0VCQ|Marrow|28|15|2|6|2|17:3:1:16,32:3:1:15
#8L9J0R2QJ|SWAGMUFFIN90|29|15|0|0|0|
#GRGGPPQ8J|Pam from HR|30|15|0|0|0|
#QLYP90RPV|Ste|31|15|2|5|3|32:2:0:15,31:3:3:15
#Y2G8CC09Q|jash|32|15|1|2|2|32:2:2:15
#R2GPPJ220|das|33|15|0|0|0|
#V2CC2RRP|-13lackHawk-|34|13|2|5|3|35:3:1:13,33:2:2:18
#282LUL20P|silent killer|35|11|2|3|3|35:2:2:13,34:1:1:16
"""),

("1023050439","10/23/26","chandler school","35v35","""
#QY99LUG8Q|Masterp;)|1|18|2|4|0|2:2:0:18,5:2:0:18
#GQJUGLQRQ|stage6yo|2|18|0|0|0|
#QL8CV0P0|gen|3|18|2|5|5|3:3:3:18,2:2:2:18
#QU9J0RYY8|Tupac|4|18|2|4|3|4:3:3:18,6:1:0:18
#UYLPYCPR|THÒR|5|18|2|5|5|5:2:2:18,1:3:3:18
#209J8J0RL|Big Steppa|6|17|2|5|1|2:2:0:18,5:3:1:18
#G0VGRUCC|SwiftyKinja|7|17|2|5|5|14:3:3:16,16:2:2:16
#99P9VPUY|SWAG-YOLO|8|18|2|4|4|7:2:2:18,6:2:2:18
#GV80Y9L0Y|studkiller|9|17|2|6|6|9:3:3:17,8:3:3:17
#L9JGLLYQ|Mason|10|17|2|4|0|7:2:0:18,6:2:0:18
#R00L0CY9C|MiniPekka|11|17|2|6|4|11:3:3:16,10:3:1:16
#RQCJR8JV|SurgeGold|12|16|2|6|6|34:3:3:4,35:3:3:3
#QGGUGUQ98|Clasher JD|13|16|2|6|6|12:3:3:16,13:3:3:16
#8J2V8998|DE1|14|16|0|0|0|
#YLGQ20LP8|Brodie|15|16|2|3|3|10:2:2:16,15:1:1:16
#GRRYCUJP8|crimpo|16|16|2|4|0|2:2:0:18,1:2:0:18
#GV088PV02|roham|17|16|2|3|0|3:1:0:18,4:2:0:18
#Q8JRG00PP|Dubnation|18|16|2|5|1|11:2:0:16,6:3:1:18
#PGLV2YQC|Kizaru|19|16|2|6|4|19:3:3:16,16:3:1:16
#PGV8GJULC|Robin2hood|20|16|2|6|6|20:3:3:16,18:3:3:16
#2J9GYQRYC|Jac|21|16|0|0|0|
#22RQ0QRRL|FIGHTER|22|16|0|0|0|
#8PR2Q2CJP|Ryan.|23|16|2|4|3|31:3:3:11,16:1:0:16
#GJ92CG9VL|Mr.Joshi|24|15|0|0|0|
#9QRRRQQG9|perfectguy10104|25|15|2|6|5|22:3:3:15,15:3:2:16
#LV29URQLP|tiger king|26|15|2|5|3|21:3:3:16,7:2:0:18
#QR8LP8LUL|jukes\md|27|15|2|4|3|16:1:0:16,29:3:3:13
#GJ20RJ8RP|arius67'|28|15|2|6|6|26:3:3:15,17:3:3:16
#GJLRURGC2|Cole|29|15|2|6|6|24:3:3:15,25:3:3:15
#YVCJC0VCQ|Marrow|30|15|2|6|4|28:3:3:15,7:3:1:18
#P9JPJ80CG|Aye|31|15|0|0|0|
#8L9J0R2QJ|SWAGMUFFIN90|32|15|0|0|0|
#GRGGPPQ8J|Pam from HR|33|15|2|6|6|33:3:3:7,32:3:3:10
#QLYP90RPV|Ste|34|15|2|6|6|27:3:3:15,30:3:3:12
#Y2G8CC09Q|jash|35|15|1|3|3|23:3:3:15
"""),

("1021042704","10/21/26","Земля","35v35","""
#QY99LUG8Q|Masterp;)|1|18|2|5|0|2:3:0:18,1:2:0:18
#GQJUGLQRQ|stage6yo|2|18|0|0|0|
#QL8CV0P0|gen|3|18|2|4|4|3:1:1:18,2:3:3:18
#QU9J0RYY8|Tupac|4|18|2|4|3|4:3:3:18,3:1:0:18
#209J8J0RL|Big Steppa|5|17|2|5|1|1:2:0:18,10:3:1:17
#G0VGRUCC|SwiftyKinja|6|17|2|4|2|9:1:1:18,18:3:1:16
#99P9VPUY|SWAG-YOLO|7|18|2|6|6|7:3:3:17,6:3:3:17
#L9JGLLYQ|Mason|8|17|2|5|5|5:3:3:18,1:2:2:18
#GV80Y9L0Y|studkiller|9|17|2|4|1|9:3:1:18,1:1:0:18
#82G8C2YJ9|Slime|10|17|2|5|0|1:2:0:18,3:3:0:18
#R00L0CY9C|MiniPekka|11|17|2|6|6|11:3:3:17,8:3:3:17
#RQCJR8JV|SurgeGold|12|16|0|0|0|
#QGGUGUQ98|Clasher JD|13|16|2|5|5|13:2:2:16,14:3:3:16
#8J2V8998|DE1|14|16|1|3|1|13:3:1:16
#YLGQ20LP8|Brodie|15|16|2|5|4|9:2:1:18,35:3:3:14
#GRRYCUJP8|crimpo|16|16|2|6|5|16:3:3:16,3:3:2:18
#GV088PV02|roham|17|16|2|3|1|6:1:0:17,10:2:1:17
#Q8JRG00PP|Dubnation|18|16|2|5|3|18:2:2:16,26:3:1:15
#PGLV2YQC|Kizaru|19|16|2|6|6|19:3:3:16,25:3:3:17
#PGV8GJULC|Robin2hood|20|16|2|6|6|21:3:3:16,17:3:3:16
#2J9GYQRYC|Jac|21|16|1|2|0|1:2:0:18
#22RQ0QRRL|FIGHTER|22|16|2|5|3|15:3:3:16,13:2:0:16
#GJ92CG9VL|Mr.Joshi|23|15|2|5|1|29:3:1:15,32:2:0:15
#PYC8PLU8|#AgentKush007|24|15|2|6|6|24:3:3:16,23:3:3:16
#LV29URQLP|tiger king|25|15|2|4|4|12:3:3:17,10:1:1:17
#9QRRRQQG9|perfectguy10104|26|15|2|5|5|26:2:2:15,27:3:3:15
#QR8LP8LUL|jukes\md|27|15|2|6|6|20:3:3:18,22:3:3:16
#GJ20RJ8RP|arius67'|28|15|2|4|0|1:1:0:18,7:3:0:17
#GJLRURGC2|Cole|29|15|2|5|5|29:2:2:15,28:3:3:15
#YVCJC0VCQ|Marrow|30|15|2|5|1|32:3:1:15,1:2:0:18
#8L9J0R2QJ|SWAGMUFFIN90|31|15|0|0|0|
#GRGGPPQ8J|Pam from HR|32|15|2|5|5|32:2:2:15,33:3:3:16
#QLYP90RPV|Ste|33|15|2|6|3|34:3:3:15,33:3:0:16
#Y2G8CC09Q|jash|34|15|2|6|6|30:3:3:15,31:3:3:15
#V2CC2RRP|-13lackHawk-|35|13|0|0|0|
"""),

("1021035126","10/21/26","Земля","35v35","""
#QY99LUG8Q|Masterp;)|1|18|0|0|0|
#GQJUGLQRQ|stage6yo|2|18|0|0|0|
#QL8CV0P0|gen|3|18|0|0|0|
#QU9J0RYY8|Tupac|4|18|0|0|0|
#209J8J0RL|Big Steppa|5|17|0|0|0|
#G0VGRUCC|SwiftyKinja|6|17|0|0|0|
#99P9VPUY|SWAG-YOLO|7|18|0|0|0|
#L9JGLLYQ|Mason|8|17|0|0|0|
#GV80Y9L0Y|studkiller|9|17|0|0|0|
#82G8C2YJ9|Slime|10|17|0|0|0|
#R00L0CY9C|MiniPekka|11|17|0|0|0|
#RQCJR8JV|SurgeGold|12|16|0|0|0|
#QGGUGUQ98|Clasher JD|13|16|0|0|0|
#8J2V8998|DE1|14|16|0|0|0|
#YLGQ20LP8|Brodie|15|16|0|0|0|
#GRRYCUJP8|crimpo|16|16|0|0|0|
#GV088PV02|roham|17|16|0|0|0|
#Q8JRG00PP|Dubnation|18|16|0|0|0|
#PGLV2YQC|Kizaru|19|16|0|0|0|
#PGV8GJULC|Robin2hood|20|16|0|0|0|
#2J9GYQRYC|Jac|21|16|0|0|0|
#22RQ0QRRL|FIGHTER|22|16|0|0|0|
#GJ92CG9VL|Mr.Joshi|23|15|0|0|0|
#PYC8PLU8|#AgentKush007|24|15|0|0|0|
#LV29URQLP|tiger king|25|15|0|0|0|
#9QRRRQQG9|perfectguy10104|26|15|0|0|0|
#QR8LP8LUL|jukes\md|27|15|0|0|0|
#GJ20RJ8RP|arius67'|28|15|0|0|0|
#GJLRURGC2|Cole|29|15|0|0|0|
#YVCJC0VCQ|Marrow|30|15|0|0|0|
#8L9J0R2QJ|SWAGMUFFIN90|31|15|0|0|0|
#GRGGPPQ8J|Pam from HR|32|15|0|0|0|
#QLYP90RPV|Ste|33|15|0|0|0|
#Y2G8CC09Q|jash|34|15|0|0|0|
#V2CC2RRP|-13lackHawk-|35|13|0|0|0|
"""),

("1019040017","10/19/26","万物归尘","25v25","""
#QY99LUG8Q|Masterp;)|1|18|2|6|4|11:3:2:16,19:3:2:15
#GQJUGLQRQ|stage6yo|2|18|0|0|0|
#QL8CV0P0|gen|3|18|2|6|4|3:3:3:18,1:3:1:18
#QU9J0RYY8|Tupac|4|18|2|5|3|2:3:3:18,1:2:0:18
#209J8J0RL|Big Steppa|5|17|2|6|6|6:3:3:18,8:3:3:17
#G0VGRUCC|SwiftyKinja|6|17|2|6|0|7:3:0:17,10:3:0:16
#99P9VPUY|SWAG-YOLO|7|18|2|6|6|9:3:3:18,10:3:3:16
#L9JGLLYQ|Mason|8|17|2|6|0|1:3:0:18,2:3:0:18
#GV80Y9L0Y|studkiller|9|17|2|6|4|7:3:3:17,5:3:1:17
#82G8C2YJ9|Slime|10|17|2|6|6|23:3:3:16,24:3:3:16
#8J2V8998|DE1|11|16|2|3|0|1:2:0:18,2:1:0:18
#YLGQ20LP8|Brodie|12|16|2|6|6|12:3:3:16,18:3:3:16
#GRRYCUJP8|crimpo|13|16|2|6|6|13:3:3:16,4:3:3:18
#GV088PV02|roham|14|16|2|2|0|1:1:0:18,2:1:0:18
#Q8JRG00PP|Dubnation|15|16|2|6|6|15:3:3:16,14:3:3:16
#PGLV2YQC|Kizaru|16|16|1|3|3|16:3:3:16
#2J9GYQRYC|Jac|17|16|2|4|0|2:2:0:18,1:2:0:18
#PGV8GJULC|Robin2hood|18|16|2|4|4|19:1:1:15,21:3:3:15
#22RQ0QRRL|FIGHTER|19|16|2|4|4|11:1:1:16,22:3:3:15
#PYC8PLU8|#AgentKush007|20|15|2|6|6|25:3:3:14,20:3:3:16
#LV29URQLP|tiger king|21|15|2|4|4|5:2:2:17,1:2:2:18
#9QRRRQQG9|perfectguy10104|22|15|2|6|3|17:3:3:15,10:3:0:16
#QR8LP8LUL|jukes\md|23|15|2|3|0|9:1:0:18,19:2:0:15
#GJ20RJ8RP|arius67'|24|15|2|2|0|2:1:0:18,1:1:0:18
#YVCJC0VCQ|Marrow|25|15|2|6|0|25:3:0:14,24:3:0:16
"""),

("1017041154","10/17/26","team_4ever:","40v40","""
#QY99LUG8Q|Masterp;)|1|18|2|3|2|6:2:2:18,12:1:0:17
#GQJUGLQRQ|stage6yo|2|18|0|0|0|
#QL8CV0P0|gen|3|18|2|5|5|3:2:2:18,2:3:3:18
#QU9J0RYY8|Tupac|4|18|2|6|4|4:3:3:18,3:3:1:18
#UYLPYCPR|THÒR|5|18|2|5|5|1:3:3:18,5:2:2:18
#Q8JLVLGL2|Ashutosh|6|18|2|3|3|12:1:1:17,7:2:2:18
#209J8J0RL|Big Steppa|7|17|2|5|2|6:3:1:18,12:2:1:17
#G0VGRUCC|SwiftyKinja|8|17|2|6|6|9:3:3:17,10:3:3:17
#99P9VPUY|SWAG-YOLO|9|18|2|6|4|8:3:3:18,5:3:1:18
#L9JGLLYQ|Mason|10|17|2|6|2|7:3:1:18,12:3:1:17
#82G8C2YJ9|Slime|11|17|2|6|4|16:3:1:17,18:3:3:16
#QP0CU0UC8|stage5yo|12|17|0|0|0|
#RQCJR8JV|SurgeGold|13|16|2|5|1|1:2:0:18,40:3:1:13
#20PL28LUQ|Hunter B|14|16|0|0|0|
#8J2V8998|DE1|15|16|0|0|0|
#QGGUGUQ98|Clasher JD|16|16|2|5|5|20:3:3:16,17:2:2:16
#YLGQ20LP8|Brodie|17|16|2|6|6|29:3:3:15,30:3:3:15
#GV088PV02|roham|18|16|2|2|0|2:1:0:18,8:1:0:18
#GRRYCUJP8|crimpo|19|16|2|6|6|11:3:3:17,13:3:3:17
#Q8JRG00PP|Dubnation|20|16|2|6|6|33:3:3:15,34:3:3:15
#PGLV2YQC|Kizaru|21|16|1|3|1|17:3:1:16
#2J9GYQRYC|Jac|22|16|2|6|4|36:3:3:15,37:3:1:14
#PGV8GJULC|Robin2hood|23|16|2|6|6|19:3:3:16,14:3:3:17
#22RQ0QRRL|FIGHTER|24|16|1|3|3|21:3:3:16
#GJ92CG9VL|Mr.Joshi|25|15|2|4|2|23:2:0:15,31:2:2:15
#PYC8PLU8|#AgentKush007|26|15|2|6|4|25:3:3:15,24:3:1:15
#9QRRRQQG9|perfectguy10104|27|15|2|4|2|24:2:2:15,23:2:0:15
#LV29URQLP|tiger king|28|15|2|4|4|16:2:2:17,15:2:2:17
#QR8LP8LUL|jukes\md|29|15|2|6|6|27:3:3:15,28:3:3:15
#GJ20RJ8RP|arius67'|30|15|2|6|4|26:3:3:16,15:3:1:17
#GJLRURGC2|Cole|31|15|2|6|2|23:3:1:15,31:3:1:15
#YVCJC0VCQ|Marrow|32|15|2|6|4|32:3:3:15,39:3:1:13
#P9JPJ80CG|Aye|33|15|0|0|0|
#8L9J0R2QJ|SWAGMUFFIN90|34|15|0|0|0|
#GRGGPPQ8J|Pam from HR|35|15|2|5|3|35:3:3:14,37:2:0:14
#Y2G8CC09Q|jash|36|15|2|5|5|22:3:3:15,23:2:2:15
#R2GPPJ220|das|37|15|0|0|0|
#QLYP90RPV|Ste|38|14|2|5|5|38:3:3:14,37:2:2:14
#V2CC2RRP|-13lackHawk-|39|13|0|0|0|
#282LUL20P|silent killer|40|11|2|4|4|40:2:2:13,39:2:2:13
"""),

("1014170912","10/14/26","✌BD FRIEND'S✌","25v25","""
#QY99LUG8Q|Masterp;)|1|18|2|4|2|3:2:0:18,5:2:2:18
#GQJUGLQRQ|stage6yo|2|18|2|6|2|7:3:1:17,13:3:1:16
#QL8CV0P0|gen|3|18|2|4|2|1:3:1:18,2:1:1:18
#UYLPYCPR|THÒR|4|18|2|6|5|4:3:3:18,2:3:2:18
#Q8JLVLGL2|Ashutosh|5|18|1|2|2|7:2:2:17
#209J8J0RL|Big Steppa|6|17|2|6|2|3:3:1:18,5:3:1:18
#G0VGRUCC|SwiftyKinja|7|17|2|4|4|13:2:2:16,14:2:2:16
#99P9VPUY|SWAG-YOLO|8|18|2|6|6|8:3:3:17,6:3:3:18
#L9JGLLYQ|Mason|9|17|2|5|2|1:2:2:18,2:3:0:18
#R00L0CY9C|MiniPekka|10|17|2|6|6|10:3:3:17,9:3:3:17
#QGGUGUQ98|Clasher JD|11|16|2|5|1|14:3:1:16,10:2:0:17
#8J2V8998|DE1|12|16|2|4|0|2:2:0:18,3:2:0:18
#GRRYCUJP8|crimpo|13|16|2|5|0|3:2:0:18,2:3:0:18
#Q8JRG00PP|Dubnation|14|16|2|6|6|18:3:3:16,19:3:3:15
#22RQ0QRRL|FIGHTER|15|16|2|2|0|2:1:0:18,3:1:0:18
#PGV8GJULC|Robin2hood|16|16|2|5|5|16:3:3:16,15:2:2:16
#2J9GYQRYC|Jac|17|16|2|5|3|17:3:3:16,14:2:0:16
#GJ20RJ8RP|arius67'|18|15|2|5|5|12:3:3:16,3:2:2:18
#QR8LP8LUL|jukes\md|19|15|2|6|4|11:3:3:18,15:3:1:16
#YVCJC0VCQ|Marrow|20|15|2|6|6|21:3:3:15,20:3:3:15
#P9JPJ80CG|Aye|21|15|2|4|0|13:2:0:16,14:2:0:16
#8L9J0R2QJ|SWAGMUFFIN90|22|15|0|0|0|
#R2GPPJ220|das|23|15|2|6|6|23:3:3:15,22:3:3:15
#GRGGPPQ8J|Pam from HR|24|15|2|6|0|25:3:0:16,24:3:0:16
#Y2G8CC09Q|jash|25|15|2|6|6|25:3:3:16,24:3:3:16
"""),

("1012003716","10/12/26","Ability Star","25v25","""
#QY99LUG8Q|Masterp;)|1|18|2|4|3|3:3:3:18,2:1:0:18
#GQJUGLQRQ|stage6yo|2|18|2|5|4|2:2:1:18,4:3:3:18
#QL8CV0P0|gen|3|18|2|4|4|1:3:3:18,2:1:1:18
#QU9J0RYY8|Tupac|4|18|2|6|1|2:3:1:18,1:3:0:18
#209J8J0RL|Big Steppa|5|17|2|6|6|5:3:3:18,14:3:3:15
#G0VGRUCC|SwiftyKinja|6|17|2|5|5|6:2:2:17,18:3:3:15
#99P9VPUY|SWAG-YOLO|7|18|2|6|4|7:3:3:17,6:3:1:17
#R00L0CY9C|MiniPekka|8|17|2|5|2|10:2:2:16,5:3:0:18
#QP0CU0UC8|stage5yo|9|16|2|6|6|8:3:3:17,9:3:3:16
#QPLCGG9CR|St.Markus|10|16|2|5|0|1:2:0:18,10:3:0:16
#YLGQ20LP8|Brodie|11|16|2|6|3|21:3:3:15,11:3:0:16
#GV088PV02|roham|12|16|2|1|0|1:1:0:18,3:0:0:18
#GRRYCUJP8|crimpo|13|16|2|6|1|10:3:1:16,1:3:0:18
#22RQ0QRRL|FIGHTER|14|16|2|4|3|17:3:3:15,1:1:0:18
#PGV8GJULC|Robin2hood|15|16|2|6|6|12:3:3:16,11:3:3:16
#2J9GYQRYC|Jac|16|15|0|0|0|
#GJ92CG9VL|Mr.Joshi|17|15|2|2|0|1:1:0:18,6:1:0:17
#LV29URQLP|tiger king|18|15|2|5|0|12:3:0:16,7:2:0:17
#QR8LP8LUL|jukes\md|19|15|2|6|6|15:3:3:18,19:3:3:16
#GJ20RJ8RP|arius67'|20|15|2|6|6|13:3:3:16,16:3:3:15
#YVCJC0VCQ|Marrow|21|15|2|6|4|23:3:1:14,20:3:3:15
#8L9J0R2QJ|SWAGMUFFIN90|22|15|0|0|0|
#GRGGPPQ8J|Pam from HR|23|14|2|5|5|23:2:2:14,22:3:3:16
#CUY9L0UP|NightCrawler|24|14|2|6|6|24:3:3:14,25:3:3:13
#282LUL20P|silent killer|25|11|1|0|0|21:0:0:15
"""),

("902075266","10/9/26","Gladiator","30v30","""
#QY99LUG8Q|Masterp;)|1|18|1|3|3|4:3:3:17
#GQJUGLQRQ|stage6yo|2|18|1|2|2|2:2:2:18
#QL8CV0P0|gen|3|18|1|3|3|1:3:3:18
#QU9J0RYY8|Tupac|5|18|1|3|3|5:3:3:17
#209J8J0RL|Big Steppa|6|17|1|3|3|6:3:3:17
#G0VGRUCC|SwiftyKinja|7|17|1|3|3|7:3:3:17
#99P9VPUY|SWAG-YOLO|8|18|1|3|3|8:3:3:17
#GV80Y9L0Y|studkiller|9|17|1|3|3|9:3:3:17
#L9JGLLYQ|Mason|10|17|1|3|3|39:3:3:15
#82G8C2YJ9|Slime|11|17|1|3|3|10:3:3:17
#R00L0CY9C|MiniPekka|12|17|1|3|3|14:3:3:16
#QP0CU0UC8|stage5yo|14|16|1|3|3|15:3:3:16
#QPLCGG9CR|St.Markus|15|16|1|2|2|17:2:2:16
#RQCJR8JV|SurgeGold|16|16|1|1|1|18:1:1:16
#GU9VU9G0U|leo|18|16|1|2|2|19:2:2:16
#YLGQ20LP8|Brodie|20|16|1|2|2|20:2:2:16
#QGGUGUQ98|Clasher JD|21|16|1|3|3|21:3:3:16
#GV088PV02|roham|23|16|1|3|3|25:3:3:16
#GRRYCUJP8|crimpo|24|16|1|3|3|26:3:3:16
#PGLV2YQC|Kizaru|25|16|1|3|3|27:3:3:16
#Q8JRG00PP|Dubnation|26|16|1|2|2|28:2:2:16
#22RQ0QRRL|FIGHTER|27|16|1|3|3|29:3:3:16
#PGV8GJULC|Robin2hood|28|16|1|1|1|31:1:1:16
#2J9GYQRYC|Jac|29|15|1|2|2|34:2:2:16
#GJ92CG9VL|Mr.Joshi|30|15|1|2|2|38:2:2:15
#PYC8PLU8|#AgentKush007|31|15|1|3|3|37:3:3:16
#9QRRRQQG9|perfectguy10104|33|15|1|1|1|36:1:1:16
#GJ20RJ8RP|arius67'|34|15|1|3|3|11:3:3:16
#QR8LP8LUL|jukes\md|36|15|1|2|2|41:2:2:15
#YVCJC0VCQ|Marrow|37|15|1|3|3|45:3:3:15
""", False, True),

("802074577","10/8/26","Kappa Sigma WAR","30v30","""
#QY99LUG8Q|Masterp;)|1|18|1|2|2|3:2:2:18
#GQJUGLQRQ|stage6yo|2|18|1|3|3|2:3:3:18
#QL8CV0P0|gen|3|18|1|3|3|1:3:3:18
#QU9J0RYY8|Tupac|5|18|1|3|3|4:3:3:18
#209J8J0RL|Big Steppa|6|17|1|3|3|5:3:3:18
#G0VGRUCC|SwiftyKinja|7|17|1|1|1|6:1:1:18
#99P9VPUY|SWAG-YOLO|8|18|1|3|3|7:3:3:18
#GV80Y9L0Y|studkiller|9|17|1|3|3|8:3:3:18
#L9JGLLYQ|Mason|10|17|1|3|3|9:3:3:18
#82G8C2YJ9|Slime|11|17|1|2|2|10:2:2:18
#R00L0CY9C|MiniPekka|12|17|1|3|3|11:3:3:18
#QPLCGG9CR|St.Markus|15|16|1|2|2|13:2:2:18
#RQCJR8JV|SurgeGold|16|16|1|2|2|14:2:2:18
#GU9VU9G0U|leo|18|16|1|2|2|15:2:2:18
#YLGQ20LP8|Brodie|20|16|1|1|1|16:1:1:18
#QGGUGUQ98|Clasher JD|21|16|1|1|1|17:1:1:18
#GV088PV02|roham|23|16|1|3|3|18:3:3:18
#GRRYCUJP8|crimpo|24|16|1|2|2|19:2:2:18
#PGLV2YQC|Kizaru|25|16|1|3|3|20:3:3:18
#Q8JRG00PP|Dubnation|26|16|1|1|1|21:1:1:17
#22RQ0QRRL|FIGHTER|27|16|1|3|3|22:3:3:17
#PGV8GJULC|Robin2hood|28|16|1|1|1|23:1:1:17
#2J9GYQRYC|Jac|29|15|1|2|2|25:2:2:17
#GJ92CG9VL|Mr.Joshi|30|15|1|2|2|26:2:2:17
#PYC8PLU8|#AgentKush007|31|15|1|2|2|27:2:2:16
#9QRRRQQG9|perfectguy10104|33|15|1|3|3|30:3:3:17
#GJ20RJ8RP|arius67'|34|15|1|3|3|31:3:3:16
#QR8LP8LUL|jukes\md|36|15|1|3|3|32:3:3:15
#YVCJC0VCQ|Marrow|37|15|1|3|3|36:3:3:14
#QLYP90RPV|Ste|42|14|1|3|3|37:3:3:14
""", False, True),

("702062917","10/7/26","Astig clan","30v30","""
#QY99LUG8Q|Masterp;)|1|18|1|3|3|3:3:3:18
#GQJUGLQRQ|stage6yo|2|18|1|3|3|2:3:3:18
#QL8CV0P0|gen|3|18|1|3|3|1:3:3:18
#QU9J0RYY8|Tupac|5|18|1|3|3|4:3:3:18
#209J8J0RL|Big Steppa|6|17|1|2|2|5:2:2:18
#G0VGRUCC|SwiftyKinja|7|17|1|1|1|6:1:1:18
#99P9VPUY|SWAG-YOLO|8|18|1|3|3|7:3:3:18
#GV80Y9L0Y|studkiller|9|17|1|3|3|8:3:3:18
#L9JGLLYQ|Mason|10|17|1|3|3|9:3:3:18
#82G8C2YJ9|Slime|11|17|1|3|3|10:3:3:18
#R00L0CY9C|MiniPekka|12|17|1|2|2|11:2:2:18
#QP0CU0UC8|stage5yo|14|16|1|1|1|12:1:1:18
#QPLCGG9CR|kk|15|16|1|3|3|13:3:3:18
#RQCJR8JV|SurgeGold|16|16|1|2|2|15:2:2:18
#GU9VU9G0U|leo|18|16|1|2|2|18:2:2:17
#QGGUGUQ98|Clasher JD|19|16|1|2|2|19:2:2:17
#YLGQ20LP8|Brodie|21|16|1|3|3|20:3:3:18
#GV088PV02|roham|23|16|1|3|3|21:3:3:16
#GRRYCUJP8|crimpo|24|16|1|3|3|22:3:3:18
#PGLV2YQC|Kizaru|25|16|1|3|3|23:3:3:16
#Q8JRG00PP|Dubnation|26|16|1|3|3|26:3:3:16
#22RQ0QRRL|FIGHTER|27|16|1|3|3|28:3:3:15
#PGV8GJULC|Robin2hood|28|16|1|3|3|29:3:3:15
#2J9GYQRYC|Jac|29|15|1|3|3|34:3:3:14
#PYC8PLU8|#AgentKush007|31|15|1|3|3|31:3:3:15
#9QRRRQQG9|perfectguy10104|33|15|1|3|3|32:3:3:16
#GJ20RJ8RP|arius67'|34|15|1|3|3|30:3:3:16
#QR8LP8LUL|jukes\md|36|15|1|3|3|35:3:3:17
#YVCJC0VCQ|Marrow|37|15|1|3|3|36:3:3:16
#QLYP90RPV|Ste|42|14|1|2|2|37:2:2:15
""", False, True),

("602055285","10/6/26","HUAWII","30v30","""
#QY99LUG8Q|Masterp;)|1|18|1|1|1|1:1:1:18
#GQJUGLQRQ|stage6yo|2|18|1|3|3|2:3:3:18
#QL8CV0P0|gen|3|18|1|2|2|3:2:2:18
#QU9J0RYY8|Tupac|5|18|1|3|3|4:3:3:18
#209J8J0RL|Big Steppa|6|17|1|3|3|5:3:3:18
#99P9VPUY|SWAG-YOLO|7|18|1|3|3|6:3:3:18
#G0VGRUCC|SwiftyKinja|8|17|1|1|1|7:1:1:18
#GV80Y9L0Y|studkiller|9|17|1|2|2|10:2:2:18
#L9JGLLYQ|Mason|10|17|1|3|3|11:3:3:18
#82G8C2YJ9|Slime|11|17|1|2|2|13:2:2:18
#R00L0CY9C|MiniPekka|12|17|1|1|1|14:1:1:18
#QP0CU0UC8|stage5yo|14|16|1|2|2|15:2:2:18
#QPLCGG9CR|kk|15|16|1|3|3|16:3:3:18
#RQCJR8JV|SurgeGold|16|16|1|3|3|17:3:3:18
#GU9VU9G0U|leo|18|16|1|2|2|18:2:2:18
#YLGQ20LP8|Brodie|20|16|1|2|2|19:2:2:18
#QGGUGUQ98|Clasher JD|21|16|1|1|1|20:1:1:18
#GV088PV02|roham|23|16|1|1|1|21:1:1:18
#GRRYCUJP8|crimpo|24|16|1|2|2|22:2:2:18
#PGLV2YQC|Kizaru|26|16|1|3|3|24:3:3:18
#22RQ0QRRL|FIGHTER|27|16|1|2|2|25:2:2:18
#PGV8GJULC|Robin2hood|28|16|1|2|2|26:2:2:18
#2J9GYQRYC|Jac|29|15|1|2|2|27:2:2:18
#PYC8PLU8|#AgentKush007|31|15|1|2|2|29:2:2:18
#LV29URQLP|tiger king|32|15|0|0|0|
#9QRRRQQG9|perfectguy10104|33|15|1|2|2|31:2:2:18
#GJ20RJ8RP|arius67'|34|15|1|2|2|34:2:2:18
#QR8LP8LUL|jukes\md|36|15|1|3|3|39:3:3:18
#YVCJC0VCQ|Marrow|37|15|1|2|2|36:2:2:18
#QLYP90RPV|Ste|42|14|1|1|1|40:1:1:18
""", False, True),

("502045710","10/5/26","Dimond Bros","30v30","""
#QY99LUG8Q|Masterp;)|1|18|1|3|3|3:3:3:18
#GQJUGLQRQ|stage6yo|2|18|1|3|3|2:3:3:18
#QL8CV0P0|gen|3|18|1|3|3|1:3:3:18
#QU9J0RYY8|Tupac|5|18|1|3|3|4:3:3:18
#209J8J0RL|Big Steppa|6|17|1|3|3|5:3:3:18
#99P9VPUY|SWAG-YOLO|7|18|1|3|3|6:3:3:18
#G0VGRUCC|SwiftyKinja|8|17|1|3|3|7:3:3:18
#GV80Y9L0Y|studkiller|9|17|1|3|3|8:3:3:18
#L9JGLLYQ|Mason|10|17|1|3|3|9:3:3:18
#82G8C2YJ9|Slime|11|17|1|3|3|10:3:3:18
#R00L0CY9C|MiniPekka|12|17|1|3|3|11:3:3:18
#QP0CU0UC8|stage5yo|14|16|1|3|3|12:3:3:18
#QPLCGG9CR|kk|15|16|1|3|3|13:3:3:18
#RQCJR8JV|SurgeGold|16|16|1|3|3|14:3:3:18
#GU9VU9G0U|leo|18|16|1|2|2|15:2:2:18
#YLGQ20LP8|Brodie|20|16|1|2|2|16:2:2:18
#QGGUGUQ98|Clasher JD|21|16|1|3|3|17:3:3:18
#GV088PV02|roham|23|16|1|3|3|18:3:3:18
#GRRYCUJP8|crimpo|24|16|1|3|3|19:3:3:18
#PGLV2YQC|Kizaru|26|16|1|3|3|28:3:3:17
#22RQ0QRRL|FIGHTER|27|16|1|3|3|21:3:3:18
#PGV8GJULC|Robin2hood|28|16|1|3|3|22:3:3:18
#2J9GYQRYC|Jac|29|15|1|3|3|23:3:3:17
#PYC8PLU8|#AgentKush007|31|15|1|3|3|24:3:3:18
#LV29URQLP|tiger king|32|15|0|0|0|
#9QRRRQQG9|perfectguy10104|33|15|1|3|3|26:3:3:15
#GJ20RJ8RP|arius67'|35|15|1|3|3|27:3:3:16
#QR8LP8LUL|jukes\md|36|15|1|3|3|20:3:3:18
#YVCJC0VCQ|Marrow|37|15|1|3|3|29:3:3:14
#QLYP90RPV|Ste|42|14|1|3|3|30:3:3:11
""", False, True),

("402045142","10/4/26","T.T.A","30v30","""
#QY99LUG8Q|Masterp;)|1|18|1|2|2|1:2:2:18
#GQJUGLQRQ|stage6yo|2|18|1|3|3|2:3:3:18
#QL8CV0P0|gen|3|18|1|3|3|3:3:3:18
#QU9J0RYY8|Tupac|5|18|1|3|3|5:3:3:17
#209J8J0RL|Big Steppa|6|17|1|3|3|8:3:3:16
#99P9VPUY|SWAG-YOLO|7|18|1|3|3|7:3:3:17
#G0VGRUCC|SwiftyKinja|8|17|1|3|3|6:3:3:17
#GV80Y9L0Y|studkiller|9|17|1|3|3|9:3:3:16
#L9JGLLYQ|Mason|10|17|1|3|3|10:3:3:17
#82G8C2YJ9|Slime|11|17|1|3|3|11:3:3:16
#R00L0CY9C|MiniPekka|12|17|1|3|3|12:3:3:17
#QP0CU0UC8|stage5yo|14|16|1|3|3|14:3:3:16
#QPLCGG9CR|kk|15|16|1|3|3|17:3:3:15
#RQCJR8JV|SurgeGold|16|16|1|3|3|18:3:3:15
#GU9VU9G0U|leo|18|16|1|3|3|39:3:3:14
#YLGQ20LP8|Brodie|20|16|1|3|3|21:3:3:15
#QGGUGUQ98|Clasher JD|21|16|1|3|3|22:3:3:15
#GV088PV02|roham|23|16|1|3|3|25:3:3:15
#GRRYCUJP8|crimpo|24|16|1|3|3|26:3:3:15
#PGLV2YQC|Kizaru|26|16|1|3|3|40:3:3:14
#22RQ0QRRL|FIGHTER|27|16|1|2|2|28:2:2:15
#PGV8GJULC|Robin2hood|28|16|1|3|3|29:3:3:15
#GJ92CG9VL|Mr.Joshi|30|15|1|2|2|31:2:2:15
#LV29URQLP|tiger king|31|15|1|3|3|35:3:3:15
#PYC8PLU8|#AgentKush007|32|15|1|3|3|36:3:3:15
#9QRRRQQG9|perfectguy10104|33|15|1|3|3|38:3:3:14
#GJ20RJ8RP|arius67'|34|15|1|3|3|20:3:3:15
#QR8LP8LUL|jukes\md|36|15|1|3|3|27:3:3:16
#YVCJC0VCQ|Marrow|37|15|1|3|3|41:3:3:14
#P9JPJ80CG|Aye|39|15|1|3|3|42:3:3:13
""", False, True),

("301483688","10/3/26","Clan Valladolid","30v30","""
#QY99LUG8Q|Masterp;)|1|18|1|1|1|3:1:1:18
#GQJUGLQRQ|stage6yo|2|18|1|3|3|2:3:3:18
#QL8CV0P0|gen|3|18|1|3|3|1:3:3:18
#QU9J0RYY8|Tupac|5|18|1|3|3|4:3:3:18
#209J8J0RL|Big Steppa|6|17|1|3|3|5:3:3:18
#99P9VPUY|SWAG-YOLO|7|18|1|3|3|6:3:3:18
#G0VGRUCC|SwiftyKinja|8|17|1|2|2|7:2:2:18
#GV80Y9L0Y|studkiller|9|17|1|3|3|8:3:3:18
#L9JGLLYQ|Mason|10|17|1|2|2|9:2:2:18
#82G8C2YJ9|Slime|11|17|1|3|3|10:3:3:18
#R00L0CY9C|MiniPekka|12|17|1|3|3|11:3:3:18
#QP0CU0UC8|stage5yo|14|16|1|3|3|12:3:3:18
#QPLCGG9CR|kk|15|16|1|3|3|13:3:3:17
#RQCJR8JV|SurgeGold|16|16|1|2|2|14:2:2:17
#GU9VU9G0U|leo|18|16|1|2|2|15:2:2:17
#YLGQ20LP8|Brodie|20|16|1|2|2|21:2:2:16
#QGGUGUQ98|Clasher JD|21|16|1|2|2|17:2:2:17
#GV088PV02|roham|23|16|1|3|3|18:3:3:17
#GRRYCUJP8|crimpo|24|16|1|3|3|19:3:3:17
#Q8JRG00PP|Dubnation|25|16|1|3|3|20:3:3:16
#PGLV2YQC|Kizaru|26|16|1|2|2|16:2:2:17
#22RQ0QRRL|FIGHTER|27|16|1|3|3|22:3:3:16
#PGV8GJULC|Robin2hood|28|16|1|3|3|23:3:3:16
#GJ92CG9VL|Mr.Joshi|30|15|1|3|3|25:3:3:15
#LV29URQLP|tiger king|31|15|1|3|3|29:3:3:15
#PYC8PLU8|#AgentKush007|32|15|1|3|3|26:3:3:15
#9QRRRQQG9|perfectguy10104|33|15|1|3|3|27:3:3:15
#GJ20RJ8RP|arius67'|35|15|1|3|3|28:3:3:15
#QR8LP8LUL|jukes\md|36|15|1|3|3|24:3:3:18
#YVCJC0VCQ|Marrow|37|15|1|3|3|30:3:3:15
""", False, True),

("1001000758","10/1/26","Shadow Legion","30v30","""
#QY99LUG8Q|Masterp;)|1|18|2|5|3|1:2:2:18,7:3:1:17
#GQJUGLQRQ|stage6yo|2|18|2|6|5|3:3:3:17,5:3:2:17
#QL8CV0P0|gen|3|18|2|6|4|2:3:3:18,1:3:1:18
#209J8J0RL|Big Steppa|4|17|2|4|0|1:1:0:18,2:3:0:18
#99P9VPUY|SWAG-YOLO|5|18|2|4|2|5:1:1:17,9:3:1:16
#G0VGRUCC|SwiftyKinja|6|17|2|5|5|4:3:3:17,9:2:2:16
#82G8C2YJ9|Slime|7|17|2|6|6|10:3:3:16,12:3:3:16
#QP0CU0UC8|stage5yo|8|16|0|0|0|
#GU9VU9G0U|leo|9|16|2|6|6|22:3:3:15,24:3:3:15
#YLGQ20LP8|Brodie|10|16|0|0|0|
#QGGUGUQ98|Clasher JD|11|16|2|6|4|18:3:1:15,19:3:3:15
#GRRYCUJP8|crimpo|12|16|2|6|1|4:3:0:17,27:3:1:14
#QCV9CUVLR|wana|13|16|2|3|0|13:2:0:16,5:1:0:17
#Q8JRG00PP|Dubnation|14|16|2|5|5|14:2:2:16,29:3:3:14
#22RQ0QRRL|FIGHTER|15|16|2|5|3|13:3:3:16,1:2:0:18
#PGV8GJULC|Robin2hood|16|16|2|6|1|30:3:1:13,12:3:0:16
#R00L0CY9C|MiniPekka|17|17|2|6|6|17:3:3:15,6:3:3:17
#2J9GYQRYC|Jac|18|15|1|2|2|18:2:2:15
#GJ92CG9VL|Mr.Joshi|19|15|2|5|3|16:3:3:15,1:2:0:18
#LV29URQLP|tiger king|20|15|2|5|5|7:2:2:17,8:3:3:17
#PYC8PLU8|#AgentKush007|21|15|2|4|4|21:2:2:15,20:2:2:15
#GJLRURGC2|Cole|22|15|0|0|0|
#9QRRRQQG9|perfectguy10104|23|15|2|6|4|23:3:3:15,20:3:1:15
#GJ20RJ8RP|arius67'|24|15|2|6|4|21:3:1:15,25:3:3:15
#QR8LP8LUL|jukes\md|25|15|2|6|6|15:3:3:16,11:3:3:16
#YVCJC0VCQ|Marrow|26|15|2|6|4|26:3:3:15,14:3:1:16
#QQCV22LY2|slogo|27|15|2|5|5|27:2:2:14,28:3:3:14
#P9JPJ80CG|Aye|28|15|2|4|0|1:2:0:18,2:2:0:18
#8L9J0R2QJ|SWAGMUFFIN90|29|15|0|0|0|
#GRGGPPQ8J|Pam from HR|30|14|1|2|2|30:2:2:13
"""),

("928220126","9/28/26","Clan AE VN","25v25","""
#GQJUGLQRQ|stage6yo|1|18|2|6|4|1:3:3:18,2:3:1:18
#QL8CV0P0|gen|2|18|2|4|4|2:2:2:18,3:2:2:18
#209J8J0RL|Big Steppa|3|17|2|5|1|3:3:1:18,2:2:0:18
#99P9VPUY|SWAG-YOLO|4|18|2|6|4|4:3:3:18,6:3:1:17
#G0VGRUCC|SwiftyKinja|5|17|2|5|5|5:2:2:17,7:3:3:16
#QP0CU0UC8|stage5yo|6|16|2|6|4|5:3:1:17,8:3:3:16
#PG8YCC8P9|Llord_Iyke|7|16|0|0|0|
#YLGQ20LP8|Brodie|8|16|2|6|6|18:3:3:15,19:3:3:15
#QGGUGUQ98|Clasher JD|9|16|2|6|6|16:3:3:15,17:3:3:15
#GRRYCUJP8|crimpo|10|16|2|4|3|22:3:3:14,3:1:0:18
#QCV9CUVLR|wana|11|16|2|5|0|11:3:0:15,6:2:0:17
#PGLV2YQC|Kizaru|12|16|2|6|6|12:3:3:15,20:3:3:16
#GJ92CG9VL|Mr.Joshi|13|15|2|6|6|14:3:3:15,15:3:3:15
#PGV8GJULC|Robin2hood|14|16|2|6|6|23:3:3:14,24:3:3:14
#LV29URQLP|tiger king|15|15|2|6|3|25:3:3:13,6:3:0:17
#PYC8PLU8|#AgentKush007|16|15|2|5|0|16:2:0:15,15:3:0:15
#GJLRURGC2|Cole|17|15|0|0|0|
#9QRRRQQG9|perfectguy10104|18|15|2|5|5|10:3:3:15,13:2:2:15
#GJ20RJ8RP|arius67'|19|15|2|6|4|13:3:1:15,9:3:3:16
#QR8LP8LUL|jukes\md|20|15|2|5|5|6:2:2:17,11:3:3:15
#YVCJC0VCQ|Marrow|21|15|2|4|3|21:3:3:14,13:1:0:15
#P9JPJ80CG|Aye|22|15|2|6|0|13:3:0:15,10:3:0:15
#8L9J0R2QJ|SWAGMUFFIN90|23|15|0|0|0|
#GRGGPPQ8J|Pam from HR|24|14|2|6|0|23:3:0:14,22:3:0:14
#QUJLUR02G|UNSTOPPABLE ADI|25|14|0|0|0|
"""),

("926202729","9/26/26","KING WAR","35v35","""
#QY99LUG8Q|Masterp;)|1|18|0|0|0|
#GQJUGLQRQ|stage6yo|2|18|2|6|4|1:3:3:18,2:3:1:18
#QL8CV0P0|gen|3|18|2|6|3|2:3:0:18,21:3:3:16
#209J8J0RL|Big Steppa|4|17|2|4|4|2:2:2:18,3:2:2:18
#99P9VPUY|SWAG-YOLO|5|18|2|4|4|5:2:2:17,4:2:2:18
#G0VGRUCC|SwiftyKinja|6|17|2|5|3|6:2:2:17,5:3:1:17
#GV80Y9L0Y|studkiller|7|17|2|6|4|7:3:3:17,4:3:1:18
#82G8C2YJ9|Slime|8|17|0|0|0|
#QP0CU0UC8|stage5yo|9|16|2|6|2|9:3:1:16,6:3:1:17
#L82RQV8UP|YASH|10|16|0|0|0|
#GU9VU9G0U|leo|11|16|2|2|2|11:0:0:16,12:2:2:16
#8J2V8998|DE1|12|16|0|0|0|
#YLGQ20LP8|Brodie|13|16|2|4|4|13:3:3:16,9:1:1:16
#QGGUGUQ98|Clasher JD|14|16|2|6|6|11:3:3:16,10:3:3:16
#GRRYCUJP8|crimpo|15|16|2|6|2|12:3:1:16,3:3:1:18
#PGLV2YQC|Kizaru|16|16|2|6|6|16:3:3:15,30:3:3:15
#R00L0CY9C|MiniPekka|17|16|0|0|0|
#2J9GYQRYC|Jac|18|15|0|0|0|
#GJ92CG9VL|Mr.Joshi|19|15|2|5|5|19:2:2:15,20:3:3:15
#PGV8GJULC|Robin2hood|20|15|2|6|6|15:3:3:15,17:3:3:15
#LV29URQLP|tiger king|21|15|2|5|4|14:3:3:17,9:2:1:16
#PYC8PLU8|#AgentKush007|22|15|2|5|5|22:2:2:15,23:3:3:15
#GJLRURGC2|Cole|23|15|2|5|5|28:3:3:15,26:2:2:15
#9QRRRQQG9|perfectguy10104|24|15|2|6|4|24:3:3:15,22:3:1:15
#GJ20RJ8RP|arius67'|25|15|2|6|6|25:3:3:15,29:3:3:15
#QR8LP8LUL|jukes\md|26|15|2|5|3|8:3:3:18,12:2:0:16
#YVCJC0VCQ|Marrow|27|15|2|5|3|27:3:3:15,22:2:0:15
#P9JPJ80CG|Aye|28|15|2|6|4|18:3:3:15,19:3:1:15
#8L9J0R2QJ|SWAGMUFFIN90|29|15|2|5|1|32:2:0:15,33:3:1:15
#R2GPPJ220|das|30|15|0|0|0|
#QLYP90RPV|Ste|31|14|1|3|3|35:3:3:15
#GRGGPPQ8J|Pam from HR|32|14|2|4|4|32:2:2:15,31:2:2:17
#QUJLUR02G|UNSTOPPABLE ADI|33|14|2|5|5|33:2:2:15,34:3:3:14
#LPUJPCVGV|Aye 2|34|12|2|3|0|33:1:0:15,32:2:0:15
#Q88PLUP2P|Aye 3|35|11|0|0|0|
"""),

("924192801","9/24/26","Foxhound","30v30","""
#QY99LUG8Q|Masterp;)|1|18|2|5|3|4:2:2:18,25:3:1:15
#GQJUGLQRQ|stage6yo|2|18|2|6|4|3:3:3:18,4:3:1:18
#QL8CV0P0|gen|3|18|2|4|0|1:1:0:18,2:3:0:18
#209J8J0RL|Big Steppa|4|17|2|6|6|1:3:3:18,2:3:3:18
#99P9VPUY|SWAG-YOLO|5|18|2|4|2|5:1:1:18,6:3:1:18
#G0VGRUCC|SwiftyKinja|6|17|2|4|4|6:2:2:18,7:2:2:17
#GV80Y9L0Y|studkiller|7|17|2|6|6|13:3:3:16,14:3:3:16
#82G8C2YJ9|Slime|8|17|2|5|3|9:2:0:17,8:3:3:17
#QP0CU0UC8|stage5yo|9|16|2|6|2|9:3:1:17,7:3:1:17
#8J2V8998|DE1|10|16|0|0|0|
#YLGQ20LP8|Brodie|11|16|2|5|5|22:2:2:15,24:3:3:15
#QGGUGUQ98|Clasher JD|12|16|2|5|5|9:2:2:17,11:3:3:16
#GV088PV02|roham|13|16|2|2|1|17:1:1:15,4:1:0:18
#GRRYCUJP8|crimpo|14|16|2|6|2|5:3:1:18,16:3:1:15
#PGLV2YQC|Kizaru|15|16|2|6|6|15:3:3:15,27:3:3:15
#GJ92CG9VL|Mr.Joshi|16|15|2|4|1|17:2:1:15,16:2:0:15
#PGV8GJULC|Robin2hood|17|15|2|5|5|25:2:2:15,26:3:3:15
#LV29URQLP|tiger king|18|15|2|6|6|19:3:3:15,21:3:3:15
#9QRRRQQG9|perfectguy10104|19|15|2|6|2|22:3:1:15,17:3:1:15
#GJ20RJ8RP|arius67'|20|15|2|5|4|18:3:3:15,5:2:1:18
#QR8LP8LUL|jukes\md|21|15|2|5|3|6:2:0:18,20:3:3:16
#GJLRURGC2|Cole|22|15|0|0|0|
#YVCJC0VCQ|Marrow|23|15|2|5|5|23:3:3:15,16:2:2:15
#P9JPJ80CG|Aye|24|15|2|6|6|12:3:3:16,10:3:3:16
#8L9J0R2QJ|SWAGMUFFIN90|25|15|0|0|0|
#R2GPPJ220|das|26|15|0|0|0|
#QLYP90RPV|Ste|27|14|2|5|4|29:3:3:14,30:2:1:14
#GRGGPPQ8J|Pam from HR|28|14|2|6|3|30:3:1:14,28:3:2:15
#QUJLUR02G|UNSTOPPABLE ADI|29|14|0|0|0|
#LPUJPCVGV|Aye 2|30|12|2|2|2|30:1:1:14,28:1:1:15
"""),

("922190757","9/22/26","اسودالعراق111","30v30","""
#QY99LUG8Q|Masterp;)|1|18|2|4|2|1:2:2:18,2:2:0:18
#GQJUGLQRQ|stage6yo|2|18|2|5|1|4:2:0:18,8:3:1:17
#QL8CV0P0|gen|3|18|2|5|4|2:3:3:18,4:2:1:18
#209J8J0RL|Big Steppa|4|17|2|6|4|3:3:3:18,1:3:1:18
#99P9VPUY|SWAG-YOLO|5|18|2|4|3|5:3:3:18,1:1:0:18
#G0VGRUCC|SwiftyKinja|6|17|2|6|6|6:3:3:17,7:3:3:18
#GV80Y9L0Y|studkiller|7|17|2|5|3|17:3:3:16,4:2:0:18
#82G8C2YJ9|Slime|8|17|2|5|3|4:2:0:18,30:3:3:13
#QP0CU0UC8|stage5yo|9|16|2|6|6|9:3:3:16,11:3:3:17
#R00L0CY9C|MiniPekka|10|16|2|5|5|10:3:3:16,8:2:2:17
#8J2V8998|DE1|11|16|0|0|0|
#YLGQ20LP8|Brodie|12|16|2|6|6|13:3:3:16,14:3:3:16
#QGGUGUQ98|Clasher JD|13|16|2|6|6|19:3:3:15,20:3:3:15
#GV088PV02|roham|14|16|2|3|0|1:1:0:18,2:2:0:18
#GRRYCUJP8|crimpo|15|16|2|6|2|29:3:1:14,4:3:1:18
#PGLV2YQC|Kizaru|16|16|1|3|3|16:3:3:16
#2J9GYQRYC|Jac|17|15|0|0|0|
#GJ92CG9VL|Mr.Joshi|18|15|2|4|3|26:3:3:14,1:1:0:18
#PGV8GJULC|Robin2hood|19|15|2|3|0|1:2:0:18,2:1:0:18
#LV29URQLP|tiger king|20|15|2|3|0|6:2:0:17,8:1:0:17
#9QRRRQQG9|perfectguy10104|21|15|2|6|4|21:3:1:15,24:3:3:15
#GJ20RJ8RP|arius67'|22|15|2|4|4|22:3:3:15,4:1:1:18
#QR8LP8LUL|jukes\md|23|15|2|6|6|12:3:3:16,15:3:3:17
#GJLRURGC2|Cole|24|15|2|4|0|24:1:0:15,29:3:0:14
#YVCJC0VCQ|Marrow|25|15|2|6|6|25:3:3:15,18:3:3:15
#P9JPJ80CG|Aye|26|15|2|5|5|21:2:2:15,23:3:3:15
#8L9J0R2QJ|SWAGMUFFIN90|27|15|0|0|0|
#GRGGPPQ8J|Pam from HR|28|14|1|2|2|29:2:2:14
#QLYP90RPV|Ste|29|14|2|6|6|28:3:3:14,27:3:3:14
#QUJLUR02G|UNSTOPPABLE ADI|30|14|1|3|0|30:3:0:13
"""),

("922183721","9/22/26","اسودالعراق111","30v30","""
#QY99LUG8Q|Masterp;)|1|18|0|0|0|
#GQJUGLQRQ|stage6yo|2|18|0|0|0|
#QL8CV0P0|gen|3|18|0|0|0|
#209J8J0RL|Big Steppa|4|17|0|0|0|
#99P9VPUY|SWAG-YOLO|5|18|0|0|0|
#G0VGRUCC|SwiftyKinja|6|17|0|0|0|
#GV80Y9L0Y|studkiller|7|17|0|0|0|
#82G8C2YJ9|Slime|8|17|0|0|0|
#QP0CU0UC8|stage5yo|9|16|0|0|0|
#R00L0CY9C|MiniPekka|10|16|0|0|0|
#8J2V8998|DE1|11|16|0|0|0|
#YLGQ20LP8|Brodie|12|16|0|0|0|
#QGGUGUQ98|Clasher JD|13|16|0|0|0|
#GV088PV02|roham|14|16|0|0|0|
#GRRYCUJP8|crimpo|15|16|0|0|0|
#PGLV2YQC|Kizaru|16|16|0|0|0|
#2J9GYQRYC|Jac|17|15|0|0|0|
#GJ92CG9VL|Mr.Joshi|18|15|0|0|0|
#PGV8GJULC|Robin2hood|19|15|0|0|0|
#LV29URQLP|tiger king|20|15|0|0|0|
#9QRRRQQG9|perfectguy10104|21|15|0|0|0|
#GJ20RJ8RP|arius67'|22|15|0|0|0|
#QR8LP8LUL|jukes\md|23|15|0|0|0|
#GJLRURGC2|Cole|24|15|0|0|0|
#YVCJC0VCQ|Marrow|25|15|0|0|0|
#P9JPJ80CG|Aye|26|15|0|0|0|
#8L9J0R2QJ|SWAGMUFFIN90|27|15|0|0|0|
#GRGGPPQ8J|Pam from HR|28|14|0|0|0|
#QLYP90RPV|Ste|29|14|0|0|0|
#QUJLUR02G|UNSTOPPABLE ADI|30|14|0|0|0|
"""),

("920183413","9/20/26","KATSIYANIHA","25v25","""
#QY99LUG8Q|Masterp;)|1|18|2|5|4|1:2:2:18,3:3:2:18
#GQJUGLQRQ|stage6yo|2|18|2|6|1|4:3:1:18,1:3:0:18
#QL8CV0P0|gen|3|18|2|6|4|2:3:3:18,1:3:1:18
#209J8J0RL|Big Steppa|4|17|2|3|3|4:2:2:18,3:1:1:18
#99P9VPUY|SWAG-YOLO|5|18|2|4|0|1:2:0:18,2:2:0:18
#G0VGRUCC|SwiftyKinja|6|17|2|5|5|6:2:2:17,5:3:3:17
#GV80Y9L0Y|studkiller|7|17|2|6|4|11:3:3:16,6:3:1:17
#82G8C2YJ9|Slime|8|17|2|5|3|6:2:0:17,10:3:3:16
#QP0CU0UC8|stage5yo|9|16|2|6|4|21:3:1:15,23:3:3:16
#R00L0CY9C|MiniPekka|10|16|2|4|1|9:3:1:16,4:1:0:18
#8J2V8998|DE1|11|16|2|2|0|2:1:0:18,5:1:0:17
#QGGUGUQ98|Clasher JD|12|16|2|5|5|12:3:3:16,9:2:2:16
#GV088PV02|roham|13|16|2|1|0|2:1:0:18,3:0:0:18
#GRRYCUJP8|crimpo|14|16|2|6|6|8:3:3:16,7:3:3:17
#PGLV2YQC|Kizaru|15|16|1|3|3|15:3:3:17
#GJ92CG9VL|Mr.Joshi|16|15|2|4|0|1:2:0:18,2:2:0:18
#PGV8GJULC|Robin2hood|17|15|2|6|6|17:3:3:17,13:3:3:16
#LV29URQLP|tiger king|18|15|0|0|0|
#9QRRRQQG9|perfectguy10104|19|15|2|4|4|19:2:2:15,21:2:2:15
#GJ20RJ8RP|arius67'|20|15|0|0|0|
#QR8LP8LUL|jukes\md|21|15|2|6|6|16:3:3:16,14:3:3:17
#YVCJC0VCQ|Marrow|22|15|2|6|4|22:3:3:16,19:3:1:15
#P9JPJ80CG|Aye|23|15|2|6|6|18:3:3:15,20:3:3:15
#GRGGPPQ8J|Pam from HR|24|14|2|6|0|25:3:0:8,24:3:0:15
#QLYP90RPV|Ste|25|14|2|6|6|25:3:3:8,24:3:3:15
"""),

("918190141","9/18/26","Broderhood BR","25v25","""
#GQJUGLQRQ|stage6yo|1|18|2|6|6|24:3:3:14,25:3:3:13
#QL8CV0P0|gen|2|18|2|4|4|2:2:2:18,3:2:2:18
#209J8J0RL|Big Steppa|3|17|2|6|4|2:3:1:18,1:3:3:18
#99P9VPUY|SWAG-YOLO|4|18|2|5|3|8:3:3:16,1:2:0:18
#G0VGRUCC|SwiftyKinja|5|17|2|6|6|5:3:3:17,6:3:3:16
#82G8C2YJ9|Slime|6|17|2|6|6|7:3:3:16,4:3:3:17
#QP0CU0UC8|stage5yo|7|16|2|4|0|1:2:0:18,2:2:0:18
#R00L0CY9C|MiniPekka|8|16|2|5|0|8:3:0:16,1:2:0:18
#8J2V8998|DE1|9|16|0|0|0|
#YLGQ20LP8|Brodie|10|16|0|0|0|
#QGGUGUQ98|Clasher JD|11|16|2|6|6|21:3:3:15,23:3:3:15
#GV088PV02|roham|12|16|2|3|0|2:2:0:18,3:1:0:18
#PGLV2YQC|Kizaru|13|16|2|6|6|13:3:3:15,16:3:3:15
#GRRYCUJP8|crimpo|14|16|2|4|0|1:2:0:18,2:2:0:18
#GJ92CG9VL|Mr.Joshi|15|15|2|3|0|1:1:0:18,2:2:0:18
#PGV8GJULC|Robin2hood|16|15|2|6|6|14:3:3:15,12:3:3:15
#LV29URQLP|tiger king|17|15|2|5|0|11:3:0:17,8:2:0:16
#PYC8PLU8|#AgentKush007|18|15|2|6|4|20:3:3:15,22:3:1:15
#9QRRRQQG9|perfectguy10104|19|15|2|6|3|19:3:3:15,6:3:0:16
#GJ20RJ8RP|arius67'|20|15|2|6|4|18:3:3:15,3:3:1:18
#QR8LP8LUL|jukes\md|21|15|2|6|6|11:3:3:17,10:3:3:16
#YVCJC0VCQ|Marrow|22|15|2|5|5|22:2:2:15,15:3:3:15
#P9JPJ80CG|Aye|23|15|2|6|6|9:3:3:16,17:3:3:15
#8L9J0R2QJ|SWAGMUFFIN90|24|15|0|0|0|
#R2GPPJ220|das|25|15|0|0|0|
"""),

("916181639","9/16/26","VisKo","25v25","""
#GQJUGLQRQ|stage6yo|1|18|2|4|3|1:1:0:18,10:3:3:16
#QL8CV0P0|gen|2|18|2|5|5|1:2:2:18,2:3:3:18
#209J8J0RL|Big Steppa|3|17|2|6|1|1:3:1:18,2:3:0:18
#99P9VPUY|SWAG-YOLO|4|18|2|6|4|3:3:3:17,5:3:1:17
#G0VGRUCC|SwiftyKinja|5|17|2|5|5|5:2:2:17,4:3:3:17
#82G8C2YJ9|Slime|6|17|2|6|4|7:3:3:16,8:3:1:16
#QP0CU0UC8|stage5yo|7|16|0|0|0|
#8J2V8998|DE1|8|16|1|3|3|23:3:3:14
#YLGQ20LP8|Brodie|9|16|0|0|0|
#GV088PV02|roham|10|16|2|2|0|1:1:0:18,2:1:0:18
#LPVP8UVU9|☠️DESTROYER☠️|11|16|2|5|5|6:3:3:16,8:2:2:16
#2J9GYQRYC|Jac|12|15|0|0|0|
#GRRYCUJP8|crimpo|13|15|2|4|1|16:3:1:15,1:1:0:18
#GJ92CG9VL|Mr.Joshi|14|15|2|4|4|11:2:2:15,14:2:2:15
#PGV8GJULC|Robin2hood|15|15|2|6|6|15:3:3:15,12:3:3:15
#LV29URQLP|tiger king|16|15|2|6|6|20:3:3:15,22:3:3:14
#PGLV2YQC|Kizaru|17|16|2|6|4|17:3:3:15,11:3:1:15
#PYC8PLU8|#AgentKush007|18|15|2|5|5|18:3:3:15,16:2:2:15
#GJ20RJ8RP|arius67'|19|15|2|4|3|19:3:3:15,1:1:0:18
#QR8LP8LUL|jukes\md|20|15|2|6|6|13:3:3:15,9:3:3:16
#YVCJC0VCQ|Marrow|21|15|2|6|4|21:3:3:15,14:3:1:15
#8L9J0R2QJ|SWAGMUFFIN90|22|15|0|0|0|
#R2GPPJ220|das|23|15|2|6|4|24:3:1:14,25:3:3:13
#GRGGPPQ8J|Pam from HR|24|14|2|4|2|24:2:2:14,23:2:0:14
#QUJLUR02G|UNSTOPPABLE ADI|25|14|0|0|0|
"""),

("913213125","9/13/26","HöllenHunde2","30v30","""
#GQJUGLQRQ|stage6yo|1|18|2|5|3|1:3:3:18,3:2:0:18
#QL8CV0P0|gen|2|18|2|5|5|3:2:2:18,2:3:3:18
#209J8J0RL|Big Steppa|3|17|0|0|0|
#99P9VPUY|SWAG-YOLO|4|18|2|4|3|3:1:0:18,26:3:3:15
#G0VGRUCC|SwiftyKinja|5|17|2|4|4|5:3:3:18,6:1:1:18
#GV80Y9L0Y|studkiller|6|16|2|6|6|24:3:3:15,25:3:3:16
#QP0CU0UC8|stage5yo|7|16|2|5|3|7:3:1:17,4:2:2:18
#20PL28LUQ|Hunter B|8|16|2|3|3|15:1:1:15,20:2:2:15
#R00L0CY9C|MiniPekka|9|16|2|6|6|9:3:3:17,8:3:3:17
#8J2V8998|DE1|10|16|2|5|1|14:3:1:15,17:2:0:15
#YLGQ20LP8|Brodie|11|16|2|5|2|6:2:1:18,17:3:1:15
#GV088PV02|roham|12|16|2|3|0|3:2:0:18,6:1:0:18
#LPVP8UVU9|☠️DESTROYER☠️|13|16|2|5|1|6:2:0:18,20:3:1:15
#22JUR20L2|Buck|14|16|2|6|1|8:3:0:17,19:3:1:15
#82G8C2YJ9|Slime|15|17|2|5|5|7:2:2:17,13:3:3:15
#RPL0LQCR|crispyscool|16|15|0|0|0|
#GRRYCUJP8|crimpo|17|15|2|4|1|6:1:0:18,15:3:1:15
#GJ92CG9VL|Mr.Joshi|18|15|2|3|1|18:1:1:15,14:2:0:15
#PGV8GJULC|Robin2hood|19|15|2|4|4|17:2:2:15,14:2:2:15
#LV29URQLP|tiger king|20|15|2|5|5|16:3:3:15,19:2:2:15
#PGLV2YQC|Kizaru|21|15|2|6|5|21:3:3:15,18:3:2:15
#GJ20RJ8RP|arius67'|22|15|2|6|6|22:3:3:15,11:3:3:16
#YVCJC0VCQ|Marrow|23|15|2|5|4|23:3:3:15,15:2:1:15
#QR8LP8LUL|jukes\md|24|15|2|6|6|10:3:3:16,12:3:3:16
#P9JPJ80CG|Aye|25|15|0|0|0|
#8L9J0R2QJ|SWAGMUFFIN90|26|15|2|2|0|6:1:0:18,4:1:0:18
#PRCQVCCV2|Brandon|27|15|1|3|1|27:3:1:15
#GRGGPPQ8J|Pam from HR|28|14|2|5|5|27:2:2:15,30:3:3:11
#QLYP90RPV|Ste|29|14|2|6|6|28:3:3:16,29:3:3:13
#QUJLUR02G|UNSTOPPABLE ADI|30|14|0|0|0|
"""),

("911182747","9/11/26","M. HUNTERS ll","35v35","""
#2Q9C899CG|hacker123|1|18|2|6|4|1:3:1:18,3:3:3:18
#GQJUGLQRQ|stage6yo|2|18|2|5|0|1:3:0:18,2:2:0:18
#QL8CV0P0|gen|3|18|2|5|5|1:2:2:18,2:3:3:18
#209J8J0RL|Big Steppa|4|17|2|6|6|4:3:3:18,22:3:3:17
#CCRL9YRJ|choiboi601|5|17|0|0|0|
#99P9VPUY|SWAG-YOLO|6|18|2|6|6|32:3:3:16,33:3:3:15
#G0VGRUCC|SwiftyKinja|7|17|2|5|5|6:2:2:17,10:3:3:16
#L9JGLLYQ|Mason|8|16|2|6|4|6:3:1:17,5:3:3:18
#GV80Y9L0Y|studkiller|9|16|2|5|3|9:3:3:16,1:2:0:18
#QP0CU0UC8|stage5yo|10|16|0|0|0|
#QQYU92VU|eldude49|11|16|0|0|0|
#20PL28LUQ|Hunter B|12|16|0|0|0|
#R00L0CY9C|MiniPekka|13|16|2|6|6|13:3:3:16,16:3:3:16
#QPLCGG9CR|kk|14|16|2|5|5|19:2:2:16,21:3:3:16
#Y0UUGPRRU|Americanpatriot|15|16|0|0|0|
#8J2V8998|DE1|16|16|2|6|6|12:3:3:16,11:3:3:16
#YLGQ20LP8|Brodie|17|16|2|6|0|10:3:0:16,7:3:0:16
#GV088PV02|roham|18|16|2|4|3|29:3:3:15,2:1:0:18
#LPVP8UVU9|☠️DESTROYER☠️|19|16|2|6|6|7:3:3:16,8:3:3:16
#22JUR20L2|Buck|20|16|2|4|1|20:1:1:16,7:3:0:16
#82G8C2YJ9|Slime|21|16|2|6|6|17:3:3:16,18:3:3:16
#2J9GYQRYC|Jac|22|15|1|3|0|35:3:0:16
#GRRYCUJP8|crimpo|23|15|2|2|0|4:1:0:18,5:1:0:18
#GJ92CG9VL|Mr.Joshi|24|15|2|6|6|24:3:3:15,23:3:3:15
#LV29URQLP|tiger king|25|15|2|2|0|2:1:0:18,4:1:0:18
#PGV8GJULC|Robin2hood|26|15|2|6|6|26:3:3:15,25:3:3:16
#PGLV2YQC|Kizaru|27|15|1|3|0|27:3:0:15
#GJ20RJ8RP|arius67'|28|15|2|6|3|20:3:2:16,19:3:1:16
#QR8LP8LUL|jukes\md|29|15|2|6|6|15:3:3:18,14:3:3:16
#YVCJC0VCQ|Marrow|30|15|2|6|6|30:3:3:15,28:3:3:15
#P9JPJ80CG|Aye|31|15|2|6|6|31:3:3:15,27:3:3:15
#8L9J0R2QJ|SWAGMUFFIN90|32|15|2|1|0|2:1:0:18,1:0:0:18
#PRCQVCCV2|Brandon|33|15|1|1|0|33:1:0:15
#GRGGPPQ8J|Pam from HR|34|14|1|1|1|34:1:1:14
#QLYP90RPV|Ste|35|14|2|6|5|35:3:3:16,34:3:2:14
"""),

("916184486","9/9/26","GUARDIANS GUILD","30v30","""
#2Q9C899CG|hacker123|1|18|1|3|3|1:3:3:18
#GQJUGLQRQ|stage6yo|2|18|1|2|2|2:2:2:18
#QL8CV0P0|gen|3|18|1|1|1|3:1:1:18
#209J8J0RL|Big Steppa|4|17|1|3|3|4:3:3:18
#G0VGRUCC|SwiftyKinja|6|17|1|2|2|5:2:2:18
#L9JGLLYQ|Mason|7|16|1|3|3|7:3:3:18
#GV80Y9L0Y|studkiller|8|16|1|3|3|8:3:3:17
#QP0CU0UC8|stage5yo|9|16|1|3|3|9:3:3:17
#RQCJR8JV|SurgeGold|10|16|1|3|3|10:3:3:16
#R00L0CY9C|MiniPekka|12|16|1|3|3|11:3:3:16
#QPLCGG9CR|kk|13|16|1|1|1|13:1:1:17
#Y0UUGPRRU|Americanpatriot|14|16|1|3|3|15:3:3:18
#YLGQ20LP8|Brodie|16|16|1|2|2|16:2:2:17
#LPVP8UVU9|☠️DESTROYER☠️|18|16|1|3|3|17:3:3:16
#22JUR20L2|Buck|19|16|1|3|3|18:3:3:18
#2J9GYQRYC|Jac|21|15|1|2|2|19:2:2:16
#GRRYCUJP8|crimpo|22|15|1|3|3|20:3:3:16
#GJ92CG9VL|Mr.Joshi|23|15|1|3|3|21:3:3:18
#LV29URQLP|tiger king|24|15|1|3|3|22:3:3:15
#PGV8GJULC|Robin2hood|25|15|1|0|0|23:0:0:15
#PGLV2YQC|Kizaru|26|15|1|3|3|24:3:3:17
#GJ20RJ8RP|arius67'|27|15|1|3|3|23:3:3:15
#QR8LP8LUL|jukes\md|29|15|1|3|3|25:3:3:15
#YVCJC0VCQ|Marrow|30|15|1|3|3|28:3:3:15
#P9JPJ80CG|Aye|31|15|1|3|3|29:3:3:15
#8L9J0R2QJ|SWAGMUFFIN90|32|15|1|2|2|30:2:2:15
#PRCQVCCV2|Brandon|33|15|1|3|3|32:3:3:14
#GRGGPPQ8J|Pam from HR|35|14|1|3|3|33:3:3:16
#QLYP90RPV|Ste|36|14|1|3|3|34:3:3:16
#QUJLUR02G|UNSTOPPABLE ADI|37|14|0|0|0|
""", False, True),

("816183517","9/8/26","EYES EAGLE","30v30","""
#2Q9C899CG|hacker123|1|18|1|3|3|1:3:3:18
#GQJUGLQRQ|stage6yo|2|18|1|2|2|2:2:2:18
#QL8CV0P0|gen|3|18|1|3|3|3:3:3:18
#209J8J0RL|Big Steppa|4|17|1|1|1|4:1:1:18
#G0VGRUCC|SwiftyKinja|6|17|1|2|2|5:2:2:18
#L9JGLLYQ|Mason|7|16|1|2|2|6:2:2:18
#GV80Y9L0Y|studkiller|8|16|1|3|3|7:3:3:18
#QP0CU0UC8|stage5yo|9|16|1|3|3|8:3:3:18
#RQCJR8JV|SurgeGold|10|16|0|0|0|
#R00L0CY9C|MiniPekka|12|16|0|0|0|
#QPLCGG9CR|kk|13|16|1|3|3|11:3:3:17
#Y0UUGPRRU|Americanpatriot|14|16|1|3|3|12:3:3:17
#YLGQ20LP8|Brodie|17|16|1|3|3|13:3:3:17
#LPVP8UVU9|☠️DESTROYER☠️|18|16|1|3|3|14:3:3:16
#22JUR20L2|Buck|19|16|1|1|1|15:1:1:16
#2J9GYQRYC|Jac|21|15|0|0|0|
#GRRYCUJP8|crimpo|22|15|1|3|3|18:3:3:16
#GJ92CG9VL|Mr.Joshi|23|15|1|2|2|30:2:2:15
#PGV8GJULC|Robin2hood|24|15|1|3|3|21:3:3:17
#LV29URQLP|tiger king|25|15|1|2|2|22:2:2:16
#PGLV2YQC|Kizaru|26|15|1|3|3|23:3:3:16
#GJ20RJ8RP|arius67'|27|15|1|2|2|10:2:2:17
#QR8LP8LUL|jukes\md|29|15|1|3|3|26:3:3:15
#YVCJC0VCQ|Marrow|30|15|1|3|3|28:3:3:16
#P9JPJ80CG|Aye|31|15|1|3|3|29:3:3:15
#8L9J0R2QJ|SWAGMUFFIN90|32|15|1|2|2|20:2:2:16
#PRCQVCCV2|Brandon|33|15|0|0|0|
#GRGGPPQ8J|Pam from HR|35|14|1|2|2|32:2:2:15
#QLYP90RPV|Ste|36|14|1|3|3|35:3:3:16
#QUJLUR02G|UNSTOPPABLE ADI|37|14|0|0|0|
""", False, True),

("716113575","9/7/26","Fireencer","30v30","""
#2Q9C899CG|hacker123|1|18|1|3|3|1:3:3:18
#GQJUGLQRQ|stage6yo|2|18|1|2|2|3:2:2:18
#QL8CV0P0|gen|3|18|1|2|2|4:2:2:17
#209J8J0RL|Big Steppa|4|17|1|3|3|5:3:3:17
#G0VGRUCC|SwiftyKinja|6|17|1|2|2|6:2:2:17
#L9JGLLYQ|Mason|7|16|1|3|3|7:3:3:17
#GV80Y9L0Y|studkiller|8|16|1|3|3|8:3:3:17
#QP0CU0UC8|stage5yo|9|16|1|3|3|9:3:3:17
#RQCJR8JV|SurgeGold|10|16|0|0|0|
#R00L0CY9C|MiniPekka|12|16|1|3|3|11:3:3:17
#QPLCGG9CR|kk|13|16|1|2|2|12:2:2:17
#Y0UUGPRRU|Americanpatriot|14|16|1|3|3|27:3:3:15
#YLGQ20LP8|Brodie|17|16|1|2|2|15:2:2:15
#LPVP8UVU9|☠️DESTROYER☠️|18|16|1|3|3|16:3:3:15
#22JUR20L2|Buck|19|16|1|3|3|17:3:3:15
#2J9GYQRYC|Jac|21|15|1|2|2|19:2:2:15
#GRRYCUJP8|crimpo|22|15|1|3|3|20:3:3:15
#GJ92CG9VL|Mr.Joshi|23|15|1|3|3|22:3:3:15
#PGV8GJULC|Robin2hood|24|15|1|3|3|23:3:3:15
#LV29URQLP|tiger king|25|15|1|3|3|24:3:3:15
#PGLV2YQC|Kizaru|26|15|1|3|3|26:3:3:15
#GJ20RJ8RP|arius67'|27|15|1|3|3|14:3:3:16
#QR8LP8LUL|jukes\md|29|15|1|3|3|29:3:3:15
#YVCJC0VCQ|Marrow|30|15|1|3|3|30:3:3:15
#P9JPJ80CG|Aye|31|15|1|3|3|32:3:3:15
#8L9J0R2QJ|SWAGMUFFIN90|32|15|1|1|1|34:1:1:15
#PRCQVCCV2|Brandon|33|15|1|2|2|35:2:2:15
#GRGGPPQ8J|Pam from HR|35|14|1|2|2|37:2:2:15
#QLYP90RPV|Ste|36|14|1|3|3|38:3:3:14
#QUJLUR02G|UNSTOPPABLE ADI|37|14|1|2|2|39:2:2:14
""", False, True),

("616112755","9/6/26","星陨宫","30v30","""
#2Q9C899CG|hacker123|1|18|1|3|3|1:3:3:18
#GQJUGLQRQ|stage6yo|2|18|1|2|2|2:2:2:18
#QL8CV0P0|gen|3|18|1|3|3|3:3:3:18
#209J8J0RL|Big Steppa|4|17|1|2|2|4:2:2:18
#CCRL9YRJ|choiboi601|5|17|0|0|0|
#G0VGRUCC|SwiftyKinja|6|17|1|2|2|7:2:2:18
#L9JGLLYQ|Mason|7|16|1|2|2|8:2:2:18
#GV80Y9L0Y|studkiller|8|16|1|2|2|9:2:2:18
#QP0CU0UC8|stage5yo|9|16|1|3|3|10:3:3:18
#RQCJR8JV|SurgeGold|10|16|1|2|2|11:2:2:18
#R00L0CY9C|MiniPekka|12|16|1|3|3|12:3:3:18
#QPLCGG9CR|kk|13|16|1|2|2|13:2:2:18
#YLGQ20LP8|Brodie|16|16|1|2|2|14:2:2:18
#GV088PV02|roham|17|16|1|1|1|17:1:1:18
#22JUR20L2|Buck|18|16|1|2|2|18:2:2:18
#LPVP8UVU9|☠️DESTROYER☠️|20|16|1|2|2|20:2:2:18
#2J9GYQRYC|Jac|21|15|1|0|0|22:0:0:18
#GRRYCUJP8|crimpo|22|15|1|2|2|24:2:2:18
#GJ92CG9VL|Mr.Joshi|23|15|1|2|2|25:2:2:18
#PGV8GJULC|Robin2hood|25|15|1|2|2|26:2:2:18
#PGLV2YQC|Kizaru|26|15|1|2|2|27:2:2:18
#GJ20RJ8RP|arius67'|27|15|1|2|2|28:2:2:18
#QR8LP8LUL|jukes\md|29|15|1|3|3|34:3:3:18
#YVCJC0VCQ|Marrow|30|15|1|2|2|31:2:2:18
#P9JPJ80CG|Aye|31|15|1|3|3|29:3:3:17
#8L9J0R2QJ|SWAGMUFFIN90|32|15|1|2|2|36:2:2:17
#PRCQVCCV2|Brandon|33|15|1|1|1|37:1:1:16
#GRGGPPQ8J|Pam from HR|35|14|1|3|3|40:3:3:17
#QLYP90RPV|Ste|36|14|1|2|2|41:2:2:16
#QUJLUR02G|UNSTOPPABLE ADI|37|14|1|3|3|44:3:3:13
""", False, True),

("516084463","9/5/26","Mighty A-Clan","30v30","""
#2Q9C899CG|hacker123|1|18|1|3|3|1:3:3:18
#GQJUGLQRQ|stage6yo|2|18|1|2|2|2:2:2:18
#QL8CV0P0|gen|3|18|1|3|3|3:3:3:18
#209J8J0RL|Big Steppa|4|17|1|2|2|4:2:2:18
#CCRL9YRJ|choiboi601|5|17|1|2|2|34:2:2:16
#G0VGRUCC|SwiftyKinja|6|17|1|2|2|6:2:2:18
#L9JGLLYQ|Mason|7|16|1|2|2|7:2:2:18
#QP0CU0UC8|stage5yo|8|16|1|2|2|8:2:2:18
#GV80Y9L0Y|studkiller|9|16|1|2|2|9:2:2:18
#82G8C2YJ9|Slime|10|16|1|1|1|10:1:1:18
#RQCJR8JV|SurgeGold|11|16|1|2|2|11:2:2:18
#R00L0CY9C|MiniPekka|12|16|1|2|2|12:2:2:18
#20PL28LUQ|Hunter B|13|16|0|0|0|
#QPLCGG9CR|kk|14|16|1|2|2|15:2:2:18
#Y0UUGPRRU|Americanpatriot|15|16|0|0|0|
#YLGQ20LP8|Brodie|17|16|1|1|1|17:1:1:18
#GV088PV02|roham|18|16|1|2|2|18:2:2:18
#22JUR20L2|Buck|19|16|1|2|2|19:2:2:18
#LPVP8UVU9|☠️DESTROYER☠️|20|15|1|3|3|21:3:3:18
#GRRYCUJP8|crimpo|22|15|1|3|3|23:3:3:18
#GJ92CG9VL|Mr.Joshi|23|15|1|2|2|25:2:2:17
#PGV8GJULC|Robin2hood|24|15|1|3|3|26:3:3:18
#LV29URQLP|tiger king|25|15|0|0|0|
#PGLV2YQC|Kizaru|26|15|1|3|3|29:3:3:17
#GJ20RJ8RP|arius67'|27|15|1|3|3|5:3:3:18
#QR8LP8LUL|jukes\md|29|15|1|2|2|30:2:2:18
#YVCJC0VCQ|Marrow|30|15|1|1|1|36:1:1:16
#P9JPJ80CG|Aye|31|15|1|3|3|37:3:3:16
#PRCQVCCV2|Brandon|33|15|1|1|1|38:1:1:16
#QLYP90RPV|Ste|36|14|1|3|3|41:3:3:17
""", False, True),

("416082224","9/4/26","THAI ORIGINAL !","30v30","""
#2Q9C899CG|hacker123|1|18|1|2|2|1:2:2:18
#GQJUGLQRQ|stage6yo|2|18|1|3|3|2:3:3:18
#QL8CV0P0|gen|3|18|1|3|3|3:3:3:17
#209J8J0RL|Big Steppa|4|17|1|3|3|4:3:3:17
#CCRL9YRJ|choiboi601|5|17|1|2|2|5:2:2:17
#G0VGRUCC|SwiftyKinja|6|17|1|3|3|6:3:3:17
#L9JGLLYQ|Mason|7|16|1|3|3|7:3:3:17
#QP0CU0UC8|stage5yo|8|16|1|3|3|8:3:3:17
#GV80Y9L0Y|studkiller|9|16|1|3|3|9:3:3:17
#82G8C2YJ9|Slime|10|16|1|3|3|10:3:3:18
#RQCJR8JV|SurgeGold|11|16|1|3|3|11:3:3:17
#R00L0CY9C|MiniPekka|12|16|1|3|3|12:3:3:17
#20PL28LUQ|Hunter B|13|16|1|3|3|13:3:3:18
#QPLCGG9CR|kk|14|16|1|3|3|14:3:3:17
#Y0UUGPRRU|Americanpatriot|15|16|1|3|3|15:3:3:17
#YLGQ20LP8|Brodie|17|16|1|2|2|16:2:2:16
#GV088PV02|roham|18|16|1|3|3|17:3:3:16
#22JUR20L2|Buck|19|16|1|3|3|18:3:3:18
#LPVP8UVU9|☠️DESTROYER☠️|20|15|1|3|3|19:3:3:17
#GRRYCUJP8|crimpo|22|15|1|3|3|20:3:3:16
#GJ92CG9VL|Mr.Joshi|23|15|1|3|3|21:3:3:15
#LV29URQLP|tiger king|24|15|1|3|3|22:3:3:15
#PGV8GJULC|Robin2hood|25|15|1|2|2|23:2:2:15
#PGLV2YQC|Kizaru|26|15|1|3|3|24:3:3:15
#GJ20RJ8RP|arius67'|27|15|1|3|3|25:3:3:15
#QR8LP8LUL|jukes\md|29|15|1|3|3|26:3:3:18
#YVCJC0VCQ|Marrow|30|15|1|3|3|27:3:3:15
#P9JPJ80CG|Aye|31|15|1|3|3|28:3:3:14
#PRCQVCCV2|Brandon|33|15|1|3|3|29:3:3:14
#QLYP90RPV|Ste|36|14|1|3|3|30:3:3:13
""", False, True),

("316081555","9/3/26","The Dark Knight","30v30","""
#2Q9C899CG|hacker123|1|18|1|3|3|1:3:3:18
#GQJUGLQRQ|stage6yo|2|18|1|3|3|2:3:3:18
#QL8CV0P0|gen|3|18|1|3|3|3:3:3:18
#209J8J0RL|Big Steppa|4|17|1|2|2|5:2:2:18
#CCRL9YRJ|choiboi601|5|17|1|2|2|6:2:2:18
#G0VGRUCC|SwiftyKinja|6|17|1|3|3|7:3:3:18
#L9JGLLYQ|Mason|7|16|1|2|2|8:2:2:18
#GV80Y9L0Y|studkiller|9|16|1|2|2|9:2:2:17
#82G8C2YJ9|Slime|10|16|1|2|2|10:2:2:18
#RQCJR8JV|SurgeGold|11|16|1|3|3|11:3:3:17
#20PL28LUQ|Hunter B|12|16|1|2|2|14:2:2:17
#R00L0CY9C|MiniPekka|13|16|1|3|3|16:3:3:17
#QPLCGG9CR|kk|14|16|1|2|2|17:2:2:17
#Y0UUGPRRU|Americanpatriot|15|16|1|3|3|18:3:3:17
#GV088PV02|roham|17|16|1|3|3|19:3:3:17
#YLGQ20LP8|Brodie|18|16|1|2|2|20:2:2:17
#22JUR20L2|Buck|19|16|1|2|2|23:2:2:17
#LPVP8UVU9|☠️DESTROYER☠️|20|15|1|1|1|26:1:1:17
#2J9GYQRYC|Jac|21|15|1|2|2|31:2:2:17
#GRRYCUJP8|crimpo|22|15|1|3|3|33:3:3:17
#GJ92CG9VL|Mr.Joshi|23|15|1|3|3|43:3:3:17
#LV29URQLP|tiger king|24|15|1|3|3|35:3:3:16
#PGV8GJULC|Robin2hood|25|15|1|3|3|36:3:3:16
#PGLV2YQC|Kizaru|26|15|1|3|3|37:3:3:16
#GJ20RJ8RP|arius67'|27|15|1|3|3|38:3:3:16
#QR8LP8LUL|jukes\md|29|15|1|3|3|42:3:3:15
#YVCJC0VCQ|Marrow|30|15|1|2|2|34:2:2:17
#8L9J0R2QJ|SWAGMUFFIN90|32|15|1|2|2|44:2:2:15
#PRCQVCCV2|Brandon|33|15|1|3|3|45:3:3:16
#QLYP90RPV|Ste|36|14|1|2|2|47:2:2:14
""", False, True),

("315393955","9/3/26","The Dark Knight","30v30","""
#2Q9C899CG|hacker123|1|18|0|0|0|
#GQJUGLQRQ|stage6yo|2|18|0|0|0|
#QL8CV0P0|gen|3|18|0|0|0|
#209J8J0RL|Big Steppa|4|17|0|0|0|
#CCRL9YRJ|choiboi601|5|17|0|0|0|
#G0VGRUCC|SwiftyKinja|6|17|0|0|0|
#L9JGLLYQ|Mason|7|16|0|0|0|
#GV80Y9L0Y|studkiller|9|16|0|0|0|
#82G8C2YJ9|Slime|10|16|0|0|0|
#RQCJR8JV|SurgeGold|11|16|0|0|0|
#20PL28LUQ|Hunter B|12|16|0|0|0|
#R00L0CY9C|MiniPekka|13|16|0|0|0|
#QPLCGG9CR|kk|14|16|0|0|0|
#Y0UUGPRRU|Americanpatriot|15|16|0|0|0|
#GV088PV02|roham|17|16|0|0|0|
#YLGQ20LP8|Brodie|18|16|0|0|0|
#22JUR20L2|Buck|19|16|0|0|0|
#LPVP8UVU9|☠️DESTROYER☠️|20|15|0|0|0|
#2J9GYQRYC|Jac|21|15|0|0|0|
#GRRYCUJP8|crimpo|22|15|0|0|0|
#GJ92CG9VL|Mr.Joshi|23|15|0|0|0|
#LV29URQLP|tiger king|24|15|0|0|0|
#PGV8GJULC|Big_Johnson03|25|15|0|0|0|
#PGLV2YQC|Kizaru|26|15|0|0|0|
#GJ20RJ8RP|arius67'|27|15|0|0|0|
#QR8LP8LUL|jukes\md|29|15|0|0|0|
#YVCJC0VCQ|Marrow|30|15|0|0|0|
#8L9J0R2QJ|SWAGMUFFIN90|32|15|0|0|0|
#PRCQVCCV2|Brandon|33|15|0|0|0|
#QLYP90RPV|Ste|36|14|0|0|0|
""", True, True),

("901143328","9/1/26","EMPIRE","25v25","""
#GQJUGLQRQ|stage6yo|1|18|2|5|5|1:3:3:18,2:2:2:18
#QL8CV0P0|gen|2|18|1|3|1|2:3:1:18
#209J8J0RL|Big Steppa|3|17|2|5|3|5:3:3:17,2:2:0:18
#L9JGLLYQ|Mason|4|16|2|4|3|4:3:3:17,2:1:0:18
#G0VGRUCC|SwiftyKinja|5|17|2|4|0|1:2:0:18,2:2:0:18
#GV80Y9L0Y|studkiller|6|16|2|6|6|18:3:3:15,20:3:3:15
#QP0CU0UC8|stage5yo|7|16|2|5|0|1:2:0:18,3:3:0:18
#R00L0CY9C|MiniPekka|8|16|2|6|6|8:3:3:16,6:3:3:16
#Y0UUGPRRU|Americanpatriot|9|16|2|4|0|1:2:0:18,2:2:0:18
#8J2V8998|DE1|10|16|2|3|0|1:2:0:18,2:1:0:18
#GV088PV02|roham|11|16|2|6|6|11:3:3:15,10:3:3:16
#YLGQ20LP8|Brodie|12|16|2|5|0|8:2:0:16,10:3:0:16
#22JUR20L2|Buck|13|16|2|5|3|13:3:3:15,3:2:0:18
#GRRYCUJP8|crimpo|14|15|2|6|6|22:3:3:15,3:3:3:18
#GJ92CG9VL|Mr.Joshi|15|15|2|6|6|15:3:3:17,14:3:3:15
#LV29URQLP|tiger king|16|15|2|4|0|12:2:0:15,13:2:0:15
#PGLV2YQC|Kizaru|17|15|2|6|6|17:3:3:15,19:3:3:16
#GJ20RJ8RP|arius67'|18|15|2|6|6|16:3:3:15,7:3:3:16
#YVCJC0VCQ|Marrow|19|15|2|6|4|23:3:1:16,21:3:3:16
#8L9J0R2QJ|SWAGMUFFIN90|20|15|2|2|0|1:1:0:18,2:1:0:18
#P9JPJ80CG|Aye|21|15|2|6|6|9:3:3:16,12:3:3:15
#R2GPPJ220|das|22|15|0|0|0|
#GRGGPPQ8J|Pam from HR|23|14|1|3|3|25:3:3:11
#QLYP90RPV|Ste|24|14|2|5|5|24:3:3:16,23:2:2:16
#QUJLUR02G|UNSTOPPABLE ADI|25|14|0|0|0|
"""),

("830004145","8/30/26","Mohamaya friend","25v25","""
#GQJUGLQRQ|stage6yo|1|18|0|0|0|
#QL8CV0P0|gen|2|18|2|6|6|2:3:3:18,1:3:3:18
#209J8J0RL|Big Steppa|3|17|2|6|3|3:3:0:17,5:3:3:16
#L9JGLLYQ|Mason|4|16|2|6|6|3:3:3:17,4:3:3:16
#G0VGRUCC|SwiftyKinja|5|16|2|5|5|7:2:2:16,8:3:3:16
#QP0CU0UC8|stage5yo|6|16|0|0|0|
#RQCJR8JV|SurgeGold|7|16|2|3|0|1:2:0:18,2:1:0:18
#R00L0CY9C|MiniPekka|8|16|2|6|0|8:3:0:16,3:3:0:17
#Y0UUGPRRU|Americanpatriot|9|16|2|6|4|16:3:1:15,23:3:3:13
#GV088PV02|roham|10|16|2|6|6|14:3:3:15,15:3:3:15
#8J2V8998|DE1|11|16|2|3|0|2:1:0:18,3:2:0:17
#YLGQ20LP8|Brodie|12|16|2|5|5|10:3:3:16,9:2:2:16
#22JUR20L2|Buck|13|16|2|6|3|13:3:3:17,3:3:0:17
#2J9GYQRYC|Jac|14|15|0|0|0|
#GRRYCUJP8|crimpo|15|15|2|6|2|9:3:1:16,7:3:1:16
#GJ92CG9VL|Mr.Joshi|16|15|2|5|5|16:2:2:15,20:3:3:14
#LV29URQLP|tiger king|17|15|2|4|0|9:2:0:16,7:2:0:16
#PGLV2YQC|Kizaru|18|15|2|6|6|19:3:3:15,21:3:3:14
#GJ20RJ8RP|arius67'|19|15|2|6|6|18:3:3:15,6:3:3:16
#GJLRURGC2|Cole|20|15|0|0|0|
#YVCJC0VCQ|Marrow|21|15|2|3|3|18:0:0:15,17:3:3:15
#P9JPJ80CG|Aye|22|15|2|6|6|11:3:3:15,12:3:3:16
#8L9J0R2QJ|SWAGMUFFIN90|23|15|2|5|3|24:3:3:13,2:2:0:18
#GRGGPPQ8J|Pam from HR|24|14|0|0|0|
#QLYP90RPV|Ste|25|14|2|6|6|22:3:3:16,25:3:3:11
"""),

("828003619","8/28/26","invincibles","25v25","""
#GQJUGLQRQ|stage6yo|1|18|2|6|2|1:3:1:18,6:3:1:16
#QL8CV0P0|gen|2|18|2|5|5|1:2:2:18,2:3:3:18
#209J8J0RL|Big Steppa|3|17|2|5|5|3:2:2:17,4:3:3:17
#L9JGLLYQ|Mason|4|16|2|5|3|3:2:0:17,5:3:3:17
#G0VGRUCC|SwiftyKinja|5|16|2|5|5|6:2:2:16,15:3:3:15
#QP0CU0UC8|stage5yo|6|16|0|0|0|
#GV80Y9L0Y|studkiller|7|16|2|6|6|7:3:3:16,9:3:3:16
#RQCJR8JV|SurgeGold|8|16|0|0|0|
#20PL28LUQ|Hunter B|9|16|0|0|0|
#R00L0CY9C|MiniPekka|10|16|0|0|0|
#Y0UUGPRRU|Americanpatriot|11|16|2|6|2|16:3:1:15,17:3:1:16
#GV088PV02|roham|12|16|2|6|6|23:3:3:16,20:3:3:15
#8J2V8998|DE1|13|16|2|6|4|13:3:1:18,11:3:3:16
#YLGQ20LP8|Brodie|14|16|2|5|5|14:3:3:16,13:2:2:18
#GRRYCUJP8|crimpo|15|15|2|6|3|8:3:3:16,1:3:0:18
#GJ92CG9VL|Mr.Joshi|16|15|2|3|3|17:2:2:16,18:1:1:15
#LV29URQLP|tiger king|17|15|2|6|6|10:3:3:17,12:3:3:16
#PGLV2YQC|Kizaru|18|15|2|5|4|16:2:2:15,18:3:2:15
#GJ20RJ8RP|arius67'|19|15|2|6|4|19:3:3:15,3:3:1:17
#GJLRURGC2|Cole|20|15|0|0|0|
#YVCJC0VCQ|Marrow|21|15|2|6|6|22:3:3:15,21:3:3:15
#8L9J0R2QJ|SWAGMUFFIN90|22|15|0|0|0|
#R2GPPJ220|das|23|15|0|0|0|
#GRGGPPQ8J|Pam from HR|24|14|1|1|0|17:1:0:16
#QLYP90RPV|Ste|25|14|2|6|6|25:3:3:12,24:3:3:16
"""),

("825234552","8/25/26","C.S.","25v25","""
#GQJUGLQRQ|stage6yo|1|18|2|6|4|5:3:3:16,6:3:1:16
#QL8CV0P0|gen|2|18|2|6|6|1:3:3:18,2:3:3:17
#209J8J0RL|Big Steppa|3|17|2|6|0|3:3:0:17,2:3:0:17
#L9JGLLYQ|Mason|4|16|2|6|2|4:3:1:17,3:3:1:17
#G0VGRUCC|SwiftyKinja|5|16|2|4|4|6:2:2:16,4:2:2:17
#QP0CU0UC8|stage5yo|6|16|0|0|0|
#GV80Y9L0Y|studkiller|7|16|2|6|6|7:3:3:16,8:3:3:16
#R00L0CY9C|MiniPekka|8|16|2|5|3|25:3:3:13,1:2:0:18
#Y0UUGPRRU|Americanpatriot|9|16|2|5|1|11:2:0:15,15:3:1:15
#8J2V8998|DE1|10|16|2|5|3|10:3:3:16,11:2:0:15
#GV088PV02|roham|11|16|2|5|5|11:2:2:15,20:3:3:14
#YLGQ20LP8|Brodie|12|16|2|6|4|21:3:3:14,11:3:1:15
#2J9GYQRYC|Jac|13|15|0|0|0|
#GRRYCUJP8|crimpo|14|15|2|6|4|14:3:3:15,12:3:1:15
#GJ92CG9VL|Mr.Joshi|15|15|2|5|5|13:3:3:15,12:2:2:15
#LV29URQLP|tiger king|16|15|2|4|4|15:2:2:15,16:2:2:15
#PGLV2YQC|Kizaru|17|15|2|6|4|17:3:3:15,18:3:1:15
#GJ20RJ8RP|arius67'|18|15|2|5|5|9:3:3:16,3:2:2:17
#YVCJC0VCQ|Marrow|19|15|2|4|0|11:2:0:15,15:2:0:15
#GJLRURGC2|Cole|20|15|2|6|4|16:3:1:15,24:3:3:13
#8L9J0R2QJ|SWAGMUFFIN90|21|15|2|3|0|2:1:0:17,4:2:0:17
#R2GPPJ220|das|22|15|2|5|5|19:3:3:15,18:2:2:15
#GRGGPPQ8J|Pam from HR|23|14|2|5|0|20:2:0:14,21:3:0:14
#QLYP90RPV|Ste|24|14|2|6|6|22:3:3:14,23:3:3:15
#QUJLUR02G|UNSTOPPABLE ADI|25|14|0|0|0|
"""),

("823220656","8/23/26","Glo Glo Glo","25v25","""
#GQJUGLQRQ|stage6yo|1|18|2|6|4|3:3:3:18,4:3:1:17
#QL8CV0P0|gen|2|18|2|6|6|2:3:3:18,1:3:3:18
#209J8J0RL|Big Steppa|3|17|2|6|4|11:3:3:16,15:3:1:15
#L9JGLLYQ|Mason|4|16|2|5|2|4:2:2:17,1:3:0:18
#G0VGRUCC|SwiftyKinja|5|16|2|5|5|16:3:3:15,17:2:2:15
#QP0CU0UC8|stage5yo|6|16|2|6|5|12:3:2:16,13:3:3:16
#RQCJR8JV|SurgeGold|7|16|0|0|0|
#9V9QUCLJV|@INSTAGRAM|8|16|2|5|0|1:3:0:18,2:2:0:18
#R00L0CY9C|MiniPekka|9|16|2|6|6|8:3:3:16,7:3:3:16
#Y0UUGPRRU|Americanpatriot|10|16|1|3|3|10:3:3:16
#8J2V8998|DE1|11|16|2|6|2|18:3:1:15,17:3:1:15
#GV088PV02|roham|12|16|2|4|4|12:1:1:16,21:3:3:15
#YLGQ20LP8|Brodie|13|16|2|5|0|6:2:0:16,7:3:0:16
#2J9GYQRYC|Jac|14|15|0|0|0|
#GJ92CG9VL|Mr.Joshi|15|15|2|4|2|15:2:2:15,18:2:0:15
#GRRYCUJP8|crimpo|16|15|2|6|6|5:3:3:17,6:3:3:16
#LV29URQLP|tiger king|17|15|2|5|5|23:3:3:15,25:2:2:15
#GJ20RJ8RP|arius67'|18|15|2|6|6|14:3:3:15,9:3:3:16
#PGLV2YQC|Kizaru|19|15|2|6|3|19:3:3:15,22:3:0:15
#YVCJC0VCQ|Marrow|20|15|2|5|5|20:3:3:15,18:2:2:15
#R2GPPJ220|das|21|15|2|6|4|25:3:1:15,22:3:3:15
#8L9J0R2QJ|SWAGMUFFIN90|22|15|0|0|0|
#GRGGPPQ8J|Pam from HR|23|14|2|5|3|25:2:0:15,24:3:3:15
#QLYP90RPV|Ste|24|14|0|0|0|
#QUJLUR02G|UNSTOPPABLE ADI|25|13|0|0|0|
"""),

("821215142","8/21/26","PERSAIN GULF","25v25","""
#GQJUGLQRQ|stage6yo|1|18|2|6|2|4:3:1:17,16:3:1:15
#QL8CV0P0|gen|2|18|2|6|4|2:3:3:18,1:3:1:18
#209J8J0RL|Big Steppa|3|17|2|6|6|10:3:3:16,14:3:3:16
#L9JGLLYQ|Mason|4|16|2|5|5|4:2:2:17,3:3:3:18
#G0VGRUCC|SwiftyKinja|5|16|2|5|5|5:2:2:16,7:3:3:17
#82G8C2YJ9|Slime|6|16|2|6|4|8:3:3:16,5:3:1:16
#QP0CU0UC8|stage5yo|7|16|2|4|3|25:3:3:15,1:1:0:18
#RQCJR8JV|SurgeGold|8|16|2|3|0|1:1:0:18,2:2:0:18
#9V9QUCLJV|@INSTAGRAM|9|16|0|0|0|
#R00L0CY9C|MiniPekka|10|16|0|0|0|
#Y0UUGPRRU|Americanpatriot|11|16|2|6|6|11:3:3:16,6:3:3:16
#8J2V8998|DE1|12|16|2|4|0|3:2:0:18,4:2:0:17
#GV088PV02|roham|13|16|2|6|6|13:3:3:16,23:3:3:16
#GJ92CG9VL|Mr.Joshi|14|15|2|4|3|16:1:0:15,24:3:3:16
#GRRYCUJP8|crimpo|15|15|2|5|0|6:3:0:16,2:2:0:18
#YLGQ20LP8|Brodie|16|16|2|6|6|12:3:3:16,9:3:3:16
#LV29URQLP|tiger king|17|15|2|5|5|16:2:2:15,15:3:3:16
#GJ20RJ8RP|arius67'|18|15|2|5|5|17:3:3:15,1:2:2:18
#PGLV2YQC|Kizaru|19|15|2|6|3|19:3:3:15,9:3:0:16
#GJLRURGC2|Cole|20|15|2|6|6|20:3:3:16,18:3:3:15
#YVCJC0VCQ|Marrow|21|15|2|6|6|21:3:3:16,22:3:3:15
#R2GPPJ220|das|22|15|2|4|0|3:2:0:18,6:2:0:16
#8L9J0R2QJ|SWAGMUFFIN90|23|14|2|2|0|3:2:0:18,4:0:0:17
#QUJLUR02G|UNSTOPPABLE ADI|24|13|0|0|0|
#Q9GU8LQPV|Lil Slime|25|13|0|0|0|
"""),

("819221340","8/19/26","TacticRebellion","30v30","""
#QL8CV0P0|gen|1|18|2|6|4|1:3:1:18,5:3:3:17
#GQJUGLQRQ|stage6yo|2|18|2|5|3|1:2:2:18,2:3:1:18
#209J8J0RL|Big Steppa|3|17|2|6|6|3:3:3:18,6:3:3:17
#L9JGLLYQ|Mason|4|16|2|5|5|4:3:3:17,2:2:2:18
#G0VGRUCC|SwiftyKinja|5|16|2|6|6|11:3:3:16,12:3:3:16
#82G8C2YJ9|Slime|6|16|0|0|0|
#QP0CU0UC8|stage5yo|7|16|2|6|4|15:3:3:15,14:3:1:15
#GV80Y9L0Y|studkiller|8|16|2|6|6|8:3:3:16,7:3:3:16
#RQCJR8JV|SurgeGold|9|16|1|2|0|1:2:0:18
#9V9QUCLJV|@INSTAGRAM|10|16|2|2|0|1:1:0:18,2:1:0:18
#R00L0CY9C|MiniPekka|11|16|2|4|0|11:2:0:16,10:2:0:16
#Y0UUGPRRU|Americanpatriot|12|16|2|6|6|19:3:3:15,20:3:3:15
#8J2V8998|DE1|13|16|2|6|6|10:3:3:16,9:3:3:16
#GV088PV02|roham|14|16|2|5|5|14:2:2:15,13:3:3:15
#2J9GYQRYC|Jac|15|15|0|0|0|
#GJ92CG9VL|Mr.Joshi|16|15|2|5|5|16:3:3:15,17:2:2:15
#YLGQ20LP8|Brodie|17|15|2|5|0|13:2:0:15,14:3:0:15
#GRRYCUJP8|crimpo|18|15|2|6|4|17:3:1:15,18:3:3:15
#LV29URQLP|tiger king|19|15|2|4|0|8:2:0:16,12:2:0:16
#GJ20RJ8RP|arius67'|20|15|2|4|0|2:2:0:18,5:2:0:17
#PGLV2YQC|Kizaru|21|15|2|6|3|21:3:3:15,22:3:0:15
#GJLRURGC2|Cole|22|15|2|6|0|28:3:0:14,30:3:0:13
#YVCJC0VCQ|Marrow|23|15|2|6|5|25:3:2:15,22:3:3:15
#R2GPPJ220|das|24|15|2|6|6|24:3:3:15,23:3:3:15
#GRGGPPQ8J|Pam from HR|25|14|2|4|4|30:3:3:13,25:1:1:15
#8L9J0R2QJ|SWAGMUFFIN90|26|14|2|1|0|1:0:0:18,2:1:0:18
#QLYP90RPV|Ste|27|14|2|6|6|27:3:3:15,28:3:3:14
#QUJLUR02G|UNSTOPPABLE ADI|28|13|2|6|6|29:3:3:15,26:3:3:15
#R9QJ8YC8Q|donation bot DE|29|13|2|3|0|30:1:0:13,29:2:0:15
#Q9GU8LQPV|Lil Slime|30|13|0|0|0|
"""),

("817174715","8/17/26","SLUSHERERS (:","25v25","""
#QL8CV0P0|gen|1|18|2|5|5|1:2:2:18,2:3:3:18
#GQJUGLQRQ|stage6yo|2|17|2|6|4|1:3:1:18,3:3:3:17
#209J8J0RL|Big Steppa|3|17|2|6|4|6:3:1:16,7:3:3:16
#L9JGLLYQ|Mason|4|16|2|3|2|1:1:0:18,4:2:2:17
#G0VGRUCC|SwiftyKinja|5|16|2|5|5|6:2:2:16,5:3:3:17
#GV80Y9L0Y|studkiller|6|16|2|6|6|11:3:3:16,12:3:3:16
#RQCJR8JV|SurgeGold|7|16|1|2|0|1:2:0:18
#9V9QUCLJV|@INSTAGRAM|8|16|2|6|2|15:3:2:15,1:3:0:18
#R00L0CY9C|MiniPekka|9|16|2|5|3|22:3:3:15,1:2:0:18
#Y0UUGPRRU|Americanpatriot|10|16|2|6|6|8:3:3:16,10:3:3:16
#QP0CU0UC8|stage5yo|11|16|2|6|4|9:3:3:16,4:3:1:17
#8J2V8998|DE1|12|16|2|6|5|16:3:2:16,17:3:3:15
#GV088PV02|roham|13|16|2|6|6|13:3:3:18,14:3:3:16
#GJ92CG9VL|Mr.Joshi|14|15|2|4|1|25:3:1:14,2:1:0:18
#YLGQ20LP8|Brodie|15|15|2|2|2|15:1:1:15,16:1:1:16
#LV29URQLP|tiger king|16|15|2|4|0|9:1:0:16,13:3:0:18
#GRRYCUJP8|crimpo|17|15|2|3|0|1:2:0:18,2:1:0:18
#PGLV2YQC|Kizaru|18|15|2|6|4|18:3:3:15,24:3:1:16
#GJLRURGC2|Cole|19|15|2|6|6|19:3:3:15,23:3:3:15
#YVCJC0VCQ|Marrow|20|15|2|6|6|20:3:3:16,21:3:3:15
#GRGGPPQ8J|Pam from HR|21|14|0|0|0|
#8L9J0R2QJ|SWAGMUFFIN90|22|14|2|2|0|2:1:0:18,3:1:0:17
#QLYP90RPV|Ste|23|14|2|4|3|25:2:2:14,24:2:1:16
#R02R82YG9|DandyPickle|24|14|2|2|1|24:1:1:16,25:1:0:14
#QUJLUR02G|UNSTOPPABLE ADI|25|13|0|0|0|
"""),

("815144515","8/15/26","رينيه سوريا","25v25","""
#QL8CV0P0|gen|1|18|2|5|5|1:2:2:18,2:3:3:18
#GQJUGLQRQ|stage6yo|2|17|2|6|0|1:3:0:18,2:3:0:18
#209J8J0RL|Big Steppa|3|17|2|6|4|7:3:1:16,13:3:3:15
#L9JGLLYQ|Mason|4|16|2|6|4|4:3:3:17,1:3:1:18
#G0VGRUCC|SwiftyKinja|5|16|2|5|5|7:2:2:16,8:3:3:16
#GV80Y9L0Y|studkiller|6|16|2|6|6|6:3:3:16,9:3:3:16
#9V9QUCLJV|@INSTAGRAM|7|16|2|6|6|5:3:3:16,3:3:3:18
#R00L0CY9C|MiniPekka|8|16|2|4|0|8:3:0:16,2:1:0:18
#Y0UUGPRRU|Americanpatriot|9|16|2|6|2|14:3:1:15,15:3:1:15
#8J2V8998|DE1|10|16|2|3|0|4:1:0:17,5:2:0:16
#GV088PV02|roham|11|16|2|6|6|11:3:3:16,12:3:3:15
#2J9GYQRYC|Jac|12|15|0|0|0|
#GJ92CG9VL|Mr.Joshi|13|15|2|4|4|14:2:2:15,15:2:2:15
#YLGQ20LP8|Brodie|14|15|2|4|1|16:1:1:15,12:3:0:15
#LV29URQLP|tiger king|15|15|2|3|0|6:2:0:16,7:1:0:16
#GRRYCUJP8|crimpo|16|15|2|6|0|2:3:0:18,1:3:0:18
#PGLV2YQC|Kizaru|17|15|2|6|5|17:3:3:15,16:3:2:15
#GJ20RJ8RP|arius67'|18|15|2|6|6|18:3:3:15,10:3:3:16
#YVCJC0VCQ|Marrow|19|15|2|6|4|23:3:1:15,20:3:3:15
#GJLRURGC2|Cole|20|15|2|6|6|19:3:3:15,21:3:3:15
#GRGGPPQ8J|Pam from HR|21|14|1|2|2|23:2:2:15
#QLYP90RPV|Ste|22|14|2|6|6|24:3:3:14,22:3:3:15
#R02R82YG9|DandyPickle|23|14|2|4|3|25:3:3:13,23:1:0:15
#QUJLUR02G|UNSTOPPABLE ADI|24|13|1|0|0|25:0:0:13
#R8JRUUQ8V|de4|25|11|0|0|0|
"""),

("812163503","8/12/26","TEAM LIQUID","25v25","""
#QL8CV0P0|gen|1|18|2|5|3|1:3:1:18,3:2:2:17
#GQJUGLQRQ|stage6yo|2|17|2|6|3|17:3:3:16,1:3:0:18
#QCUCLPPJV|Gr8Conqueror|3|17|2|6|4|3:3:1:17,12:3:3:16
#209J8J0RL|Big Steppa|4|17|2|6|4|15:3:1:15,23:3:3:15
#G0VGRUCC|SwiftyKinja|5|16|2|6|6|4:3:3:17,5:3:3:16
#82G8C2YJ9|Slime|6|16|2|6|6|8:3:3:16,6:3:3:16
#RQCJR8JV|SurgeGold|7|16|0|0|0|
#9V9QUCLJV|@INSTAGRAM|8|16|2|5|5|1:2:2:18,2:3:3:17
#Y0UUGPRRU|Americanpatriot|9|16|2|6|4|22:3:1:15,24:3:3:17
#R00L0CY9C|MiniPekka|10|16|2|6|6|10:3:3:16,7:3:3:16
#8J2V8998|DE1|11|16|2|6|6|11:3:3:16,9:3:3:16
#QP0CU0UC8|stage5yo|12|16|2|3|0|1:2:0:18,2:1:0:17
#GV088PV02|roham|13|16|2|6|6|13:3:3:15,14:3:3:15
#2J9GYQRYC|Jac|14|15|2|2|0|25:1:0:15,22:1:0:15
#LV29URQLP|tiger king|15|15|2|5|0|18:3:0:16,15:2:0:15
#YLGQ20LP8|Brodie|16|15|2|5|2|15:2:2:15,11:3:0:16
#GRRYCUJP8|crimpo|17|15|2|6|0|2:3:0:17,3:3:0:17
#GJ92CG9VL|Mr.Joshi|18|15|2|5|5|18:3:3:16,16:2:2:15
#PGLV2YQC|Kizaru|19|15|2|6|4|19:3:3:15,16:3:1:15
#GJ20RJ8RP|arius67'|20|15|2|5|1|25:3:1:15,3:2:0:17
#YVCJC0VCQ|Marrow|21|15|2|5|5|21:3:3:16,25:2:2:15
#GJLRURGC2|Cole|22|15|2|5|5|20:3:3:15,22:2:2:15
#8L9J0R2QJ|SWAGMUFFIN90|23|14|0|0|0|
#QLYP90RPV|Ste|24|14|0|0|0|
#QUJLUR02G|UNSTOPPABLE ADI|25|13|0|0|0|
"""),

("916343138","8/9/26","کلبه نفسجان","30v30","""
#QL8CV0P0|gen|1|18|1|3|3|1:3:3:17
#GQJUGLQRQ|stage6yo|3|17|1|3|3|2:3:3:16
#8UC0RGJL9|RIPsj|4|17|1|3|3|3:3:3:15
#QCUCLPPJV|Gr8Conqueror|5|17|1|3|3|4:3:3:15
#L9JGLLYQ|Mason|7|16|1|3|3|5:3:3:16
#G0VGRUCC|SwiftyKinja|8|16|1|3|3|6:3:3:16
#209J8J0RL|Big Steppa|9|17|1|3|3|7:3:3:16
#82G8C2YJ9|Slime|10|16|1|3|3|8:3:3:16
#RQCJR8JV|SurgeGold|11|16|1|3|3|9:3:3:15
#9V9QUCLJV|@INSTAGRAM|13|16|1|3|3|10:3:3:15
#Y0UUGPRRU|Americanpatriot|14|16|1|3|3|11:3:3:16
#R00L0CY9C|MiniPekka|16|16|1|3|3|12:3:3:15
#GV088PV02|roham|18|16|1|3|3|13:3:3:15
#8J2V8998|DE1|19|16|1|3|3|14:3:3:15
#GQU082R20|Pratham|20|15|1|3|3|15:3:3:15
#QP0CU0UC8|stage5yo|21|15|1|3|3|16:3:3:15
#QPLCGG9CR|kk|22|15|1|3|3|17:3:3:15
#2J9GYQRYC|Jac|24|15|1|3|3|24:3:3:10
#YLGQ20LP8|Brodie|25|15|1|3|3|19:3:3:15
#LV29URQLP|tiger king|26|15|1|3|3|20:3:3:14
#GRRYCUJP8|crimpo|27|15|1|3|3|21:3:3:11
#PGLV2YQC|Kizaru|29|15|1|3|3|22:3:3:11
#LGJ9RC9Y9|Halid #1|30|15|0|0|0|
#GJ20RJ8RP|arius67'|31|15|1|3|3|18:3:3:15
#YVCJC0VCQ|Marrow|32|15|1|3|3|25:3:3:10
#GJLRURGC2|Cole|33|15|1|3|3|26:3:3:10
#PRCQVCCV2|Brandon|34|15|1|3|3|28:3:3:10
#8L9J0R2QJ|SWAGMUFFIN90|36|14|1|3|3|29:3:3:10
#QLYP90RPV|Ste|37|14|1|3|3|30:3:3:10
#R02R82YG9|DandyPickle|39|13|1|3|3|31:3:3:9
""", False, True),

("816325997","8/8/26","Xclash Indo","30v30","""
#QL8CV0P0|gen|1|18|1|3|3|1:3:3:18
#GQJUGLQRQ|stage6yo|3|17|1|3|3|2:3:3:17
#8UC0RGJL9|RIPsj|4|17|1|3|3|3:3:3:17
#QCUCLPPJV|Gr8Conqueror|5|17|1|3|3|4:3:3:16
#209J8J0RL|Big Steppa|7|17|1|3|3|7:3:3:16
#L9JGLLYQ|Mason|8|16|1|3|3|8:3:3:16
#G0VGRUCC|SwiftyKinja|9|16|1|3|3|10:3:3:16
#82G8C2YJ9|Slime|10|16|1|3|3|11:3:3:16
#RQCJR8JV|SurgeGold|11|16|1|2|2|12:2:2:16
#9V9QUCLJV|@INSTAGRAM|13|16|1|3|3|13:3:3:16
#Y0UUGPRRU|Americanpatriot|14|16|1|3|3|14:3:3:16
#GV80Y9L0Y|studkiller|15|16|1|3|3|15:3:3:16
#R00L0CY9C|MiniPekka|16|16|1|2|2|16:2:2:16
#GV088PV02|roham|18|16|1|2|2|17:2:2:16
#8J2V8998|DE1|19|16|1|3|3|18:3:3:18
#QPLCGG9CR|kk|22|15|1|3|3|19:3:3:16
#2J9GYQRYC|Jac|24|15|1|2|2|20:2:2:16
#YLGQ20LP8|Brodie|26|15|1|2|2|22:2:2:16
#GRRYCUJP8|crimpo|27|15|1|3|3|24:3:3:16
#Q9UJG0RJP|Sumairu|28|15|1|2|2|25:2:2:15
#PGLV2YQC|Kizaru|29|15|1|3|3|27:3:3:16
#LGJ9RC9Y9|Halid #1|30|15|1|2|2|28:2:2:15
#GJ20RJ8RP|arius67'|31|15|1|3|3|30:3:3:15
#YVCJC0VCQ|Marrow|32|15|1|2|2|32:2:2:15
#GJLRURGC2|Cole|33|15|1|3|3|33:3:3:15
#PRCQVCCV2|Brandon|34|15|1|1|1|34:1:1:15
#GRGGPPQ8J|Pam from HR|35|14|1|1|1|36:1:1:15
#8L9J0R2QJ|SWAGMUFFIN90|36|14|1|2|2|38:2:2:17
#QLYP90RPV|Ste|37|14|1|2|2|41:2:2:15
#R02R82YG9|DandyPickle|39|13|1|2|2|43:2:2:15
""", False, True),

("716325035","8/7/26","Sup Ercell?","30v30","""
#QL8CV0P0|gen|1|18|1|3|3|1:3:3:18
#GQJUGLQRQ|stage6yo|3|17|1|3|3|2:3:3:18
#8UC0RGJL9|RIPsj|4|17|1|2|2|3:2:2:18
#QCUCLPPJV|Gr8Conqueror|5|17|1|3|3|4:3:3:16
#209J8J0RL|Big Steppa|7|16|1|3|3|5:3:3:16
#L9JGLLYQ|Mason|8|16|1|3|3|6:3:3:16
#82G8C2YJ9|Slime|9|16|1|3|3|7:3:3:16
#G0VGRUCC|SwiftyKinja|10|16|1|3|3|8:3:3:15
#RQCJR8JV|SurgeGold|11|16|1|3|3|9:3:3:16
#UCP22QCU|Jaier_Kid|12|16|0|0|0|
#9V9QUCLJV|@INSTAGRAM|13|16|1|3|3|11:3:3:15
#GV80Y9L0Y|studkiller|14|16|1|3|3|12:3:3:15
#Y0UUGPRRU|Americanpatriot|15|16|1|3|3|13:3:3:15
#R00L0CY9C|MiniPekka|16|16|1|3|3|14:3:3:15
#GV088PV02|roham|18|16|1|3|3|15:3:3:15
#GQU082R20|Pratham|20|15|1|3|3|16:3:3:15
#QPLCGG9CR|kk|22|15|1|3|3|17:3:3:15
#2J9GYQRYC|Jac|24|15|1|3|3|18:3:3:15
#LV29URQLP|tiger king|25|15|1|3|3|19:3:3:15
#YLGQ20LP8|Brodie|26|15|1|3|3|20:3:3:16
#GRRYCUJP8|crimpo|27|15|1|3|3|21:3:3:14
#Q9UJG0RJP|Sumairu|28|15|0|0|0|
#PGLV2YQC|Kizaru|29|15|1|3|3|23:3:3:14
#LGJ9RC9Y9|Halid #1|30|15|1|3|3|24:3:3:14
#GJ20RJ8RP|arius67'|31|15|1|3|3|25:3:3:14
#YVCJC0VCQ|Marrow|32|15|1|3|3|26:3:3:14
#GJLRURGC2|Cole|33|15|1|3|3|27:3:3:14
#GRGGPPQ8J|Pam from HR|35|14|1|3|3|28:3:3:14
#8L9J0R2QJ|SWAGMUFFIN90|36|14|1|2|2|29:2:2:14
#QLYP90RPV|Ste|37|14|1|3|3|30:3:3:13
""", False, True),

("616250231","8/6/26","Blue Ice","30v30","""
#QL8CV0P0|gen|1|18|1|3|3|1:3:3:18
#GQJUGLQRQ|stage6yo|3|17|1|3|3|2:3:3:18
#8UC0RGJL9|RIPsj|4|17|1|3|3|3:3:3:16
#QCUCLPPJV|Gr8Conqueror|5|17|1|3|3|4:3:3:16
#209J8J0RL|Big Steppa|7|16|1|3|3|5:3:3:16
#L9JGLLYQ|Mason|8|16|1|3|3|6:3:3:16
#82G8C2YJ9|Slime|9|16|1|3|3|7:3:3:16
#G0VGRUCC|SwiftyKinja|10|16|1|3|3|9:3:3:16
#RQCJR8JV|SurgeGold|11|16|1|3|3|11:3:3:16
#UCP22QCU|Jaier_Kid|12|16|0|0|0|
#9V9QUCLJV|@INSTAGRAM|13|16|1|3|3|13:3:3:16
#GV80Y9L0Y|studkiller|14|16|1|3|3|14:3:3:15
#Y0UUGPRRU|Americanpatriot|15|16|1|3|3|15:3:3:15
#R00L0CY9C|MiniPekka|16|16|1|3|3|16:3:3:15
#GV088PV02|roham|18|16|1|3|3|17:3:3:15
#8J2V8998|DE1|19|16|1|3|3|18:3:3:15
#QP0CU0UC8|stage5yo|20|15|1|3|3|19:3:3:15
#GQU082R20|Pratham|21|15|1|3|3|20:3:3:15
#QPLCGG9CR|kk|22|15|1|3|3|21:3:3:15
#2J9GYQRYC|Jac|24|15|1|2|2|22:2:2:16
#LV29URQLP|tiger king|25|15|1|3|3|23:3:3:15
#YLGQ20LP8|Brodie|26|15|1|1|1|24:1:1:15
#GRRYCUJP8|crimpo|27|15|1|3|3|25:3:3:15
#Q9UJG0RJP|Sumairu|28|15|1|2|2|27:2:2:15
#PGLV2YQC|Kizaru|29|15|1|3|3|28:3:3:15
#LGJ9RC9Y9|Halid #1|30|15|1|1|1|29:1:1:15
#GJ20RJ8RP|arius67'|31|15|1|3|3|30:3:3:15
#YVCJC0VCQ|Marrow|32|15|1|3|3|33:3:3:15
#GJLRURGC2|Cole|33|15|1|3|3|35:3:3:14
#PRCQVCCV2|Brandon|34|15|1|1|1|36:1:1:14
""", False, True),

("615541331","8/6/26","Blue Ice","30v30","""
#QL8CV0P0|gen|1|18|0|0|0|
#GQJUGLQRQ|stage6yo|3|17|0|0|0|
#8UC0RGJL9|RIPsj|4|17|0|0|0|
#QCUCLPPJV|Gr8Conqueror|5|17|0|0|0|
#209J8J0RL|Big Steppa|7|16|0|0|0|
#L9JGLLYQ|Mason|8|16|0|0|0|
#82G8C2YJ9|Slime|9|16|0|0|0|
#G0VGRUCC|SwiftyKinja|10|16|0|0|0|
#RQCJR8JV|SurgeGold|11|16|0|0|0|
#UCP22QCU|Jaier_Kid|12|16|0|0|0|
#9V9QUCLJV|@INSTAGRAM|13|16|0|0|0|
#GV80Y9L0Y|studkiller|14|16|0|0|0|
#Y0UUGPRRU|Americanpatriot|15|16|0|0|0|
#R00L0CY9C|MiniPekka|16|16|0|0|0|
#GV088PV02|roham|18|16|0|0|0|
#8J2V8998|DE1|19|16|0|0|0|
#QP0CU0UC8|stage5yo|20|15|0|0|0|
#GQU082R20|Pratham|21|15|0|0|0|
#QPLCGG9CR|kk|22|15|0|0|0|
#2J9GYQRYC|Jac|24|15|0|0|0|
#LV29URQLP|tiger king|25|15|0|0|0|
#YLGQ20LP8|Brodie|26|15|0|0|0|
#GRRYCUJP8|crimpo|27|15|0|0|0|
#Q9UJG0RJP|Sumairu|28|15|0|0|0|
#PGLV2YQC|Kizaru|29|15|0|0|0|
#LGJ9RC9Y9|Halid #1|30|15|0|0|0|
#GJ20RJ8RP|arius67'|31|15|0|0|0|
#YVCJC0VCQ|Marrow|32|15|0|0|0|
#GJLRURGC2|Cole|33|15|0|0|0|
#PRCQVCCV2|Brandon|34|15|0|0|0|
""", True, True),

("515515985","8/5/26","rj","30v30","""
#QL8CV0P0|gen|1|18|1|3|3|1:3:3:18
#GQJUGLQRQ|stage6yo|3|17|1|3|3|2:3:3:18
#8UC0RGJL9|RIPsj|4|17|1|3|3|3:3:3:16
#QCUCLPPJV|Gr8Conqueror|5|17|1|3|3|4:3:3:16
#209J8J0RL|Big Steppa|7|16|1|3|3|5:3:3:16
#L9JGLLYQ|Mason|8|16|1|3|3|6:3:3:16
#G0VGRUCC|SwiftyKinja|9|16|1|3|3|7:3:3:16
#82G8C2YJ9|Slime|10|16|1|3|3|8:3:3:16
#RQCJR8JV|SurgeGold|11|16|1|3|3|9:3:3:16
#9V9QUCLJV|@INSTAGRAM|13|16|1|3|3|10:3:3:16
#GV80Y9L0Y|studkiller|14|16|1|3|3|11:3:3:16
#Y0UUGPRRU|Americanpatriot|15|16|1|3|3|12:3:3:16
#R00L0CY9C|MiniPekka|16|16|1|3|3|13:3:3:15
#8J2V8998|DE1|18|16|1|3|3|14:3:3:15
#GV088PV02|roham|19|16|1|3|3|15:3:3:15
#QP0CU0UC8|stage5yo|20|15|1|3|3|16:3:3:15
#QPLCGG9CR|kk|22|15|1|3|3|17:3:3:15
#2J9GYQRYC|Jac|24|15|1|3|3|18:3:3:12
#LV29URQLP|tiger king|25|15|1|3|3|19:3:3:13
#GRRYCUJP8|crimpo|27|15|1|3|3|20:3:3:13
#PGLV2YQC|Kizaru|29|15|1|3|3|21:3:3:12
#LGJ9RC9Y9|Halid #1|30|15|1|3|3|22:3:3:12
#GJ20RJ8RP|arius67'|31|15|1|3|3|23:3:3:12
#YVCJC0VCQ|Marrow|32|15|1|3|3|24:3:3:12
#GJLRURGC2|Cole|33|15|1|3|3|25:3:3:11
#PRCQVCCV2|Brandon|34|15|1|3|3|26:3:3:11
#GRGGPPQ8J|Pam from HR|35|14|1|3|3|27:3:3:10
#8L9J0R2QJ|SWAGMUFFIN90|36|14|1|3|3|28:3:3:9
#QLYP90RPV|Ste|37|14|1|3|3|29:3:3:8
#R02R82YG9|DandyPickle|39|13|1|3|3|30:3:3:7
""", False, True),

("415503649","8/4/26","Klate News Era","30v30","""
#QL8CV0P0|gen|1|18|1|3|3|1:3:3:18
#GQJUGLQRQ|stage6yo|3|17|1|3|3|2:3:3:18
#8UC0RGJL9|RIPsj|4|17|1|3|3|3:3:3:18
#QCUCLPPJV|Gr8Conqueror|5|17|1|2|2|4:2:2:18
#209J8J0RL|Big Steppa|7|16|1|3|3|5:3:3:18
#L9JGLLYQ|Mason|8|16|1|3|3|6:3:3:18
#G0VGRUCC|SwiftyKinja|9|16|1|2|2|7:2:2:17
#82G8C2YJ9|Slime|10|16|1|3|3|8:3:3:17
#GV80Y9L0Y|studkiller|11|16|1|3|3|9:3:3:17
#Y0UUGPRRU|Americanpatriot|12|16|1|3|3|11:3:3:17
#RQCJR8JV|SurgeGold|13|16|1|3|3|13:3:3:17
#9V9QUCLJV|@INSTAGRAM|14|16|1|3|3|14:3:3:17
#UCP22QCU|Jaier_Kid|15|16|1|2|2|15:2:2:16
#R00L0CY9C|MiniPekka|16|16|1|3|3|16:3:3:16
#8J2V8998|DE1|18|16|1|3|3|17:3:3:15
#GV088PV02|roham|19|16|1|3|3|18:3:3:15
#GQU082R20|Pratham|20|15|1|3|3|19:3:3:15
#QP0CU0UC8|stage5yo|21|15|1|3|3|28:3:3:12
#QPLCGG9CR|kk|22|15|1|3|3|21:3:3:16
#2J9GYQRYC|Jac|24|15|1|3|3|22:3:3:14
#YLGQ20LP8|Brodie|25|15|1|3|3|23:3:3:13
#GRRYCUJP8|crimpo|27|15|1|3|3|24:3:3:13
#Q9UJG0RJP|Sumairu|28|15|1|3|3|25:3:3:12
#PGLV2YQC|Kizaru|29|15|1|3|3|26:3:3:12
#LGJ9RC9Y9|Halid #1|30|15|1|3|3|27:3:3:13
#GJLRURGC2|Cole|31|15|1|3|3|20:3:3:15
#YVCJC0VCQ|Marrow|32|15|1|3|3|29:3:3:12
#PRCQVCCV2|Brandon|33|15|1|3|3|30:3:3:11
#GJ20RJ8RP|arius67'|34|15|1|3|3|31:3:3:11
#GRGGPPQ8J|Pam from HR|35|14|1|3|3|32:3:3:11
""", False, True),

("315502671","8/3/26","Premium 2","30v30","""
#QL8CV0P0|gen|1|18|1|2|2|1:2:2:18
#P08PJRQU0|Larry|2|18|0|0|0|
#GQJUGLQRQ|stage6yo|3|17|1|3|3|3:3:3:17
#8UC0RGJL9|RIPsj|4|17|1|3|3|4:3:3:17
#QCUCLPPJV|Gr8Conqueror|5|17|1|3|3|5:3:3:17
#8J9R88QC|skylaaaa|6|17|0|0|0|
#209J8J0RL|Big Steppa|7|16|1|2|2|7:2:2:16
#G0VGRUCC|SwiftyKinja|8|16|1|3|3|9:3:3:17
#82G8C2YJ9|Slime|9|16|1|3|3|10:3:3:14
#L9JGLLYQ|Mason|10|16|1|3|3|11:3:3:14
#RQCJR8JV|SurgeGold|11|16|1|3|3|16:3:3:13
#GV80Y9L0Y|studkiller|12|16|1|3|3|13:3:3:13
#9V9QUCLJV|@INSTAGRAM|13|16|1|3|3|14:3:3:13
#Y0UUGPRRU|Americanpatriot|14|16|1|3|3|15:3:3:13
#UCP22QCU|Jaier_Kid|15|16|1|3|3|12:3:3:14
#R00L0CY9C|MiniPekka|16|16|1|3|3|17:3:3:13
#8J2V8998|DE1|18|16|1|3|3|18:3:3:13
#GQU082R20|Pratham|20|15|1|3|3|19:3:3:13
#QP0CU0UC8|stage5yo|21|15|1|3|3|20:3:3:13
#QPLCGG9CR|kk|22|15|1|3|3|21:3:3:13
#2J9GYQRYC|Jac|24|15|1|3|3|22:3:3:13
#YLGQ20LP8|Brodie|25|15|1|3|3|23:3:3:13
#LV29URQLP|tiger king|26|15|1|2|2|6:2:2:17
#GRRYCUJP8|crimpo|27|15|1|3|3|25:3:3:13
#PGLV2YQC|Kizaru|29|15|1|3|3|26:3:3:13
#LGJ9RC9Y9|Halid #1|30|15|1|3|3|27:3:3:13
#YVCJC0VCQ|Marrow|31|15|1|3|3|28:3:3:13
#GJLRURGC2|Cole|32|15|1|3|3|29:3:3:13
#PRCQVCCV2|Brandon|33|15|1|3|3|30:3:3:13
#GJ20RJ8RP|arius67'|34|14|1|3|3|31:3:3:13
""", False, True),

("731031148","7/31/26","TROLLERS 2","30v30","""
#QL8CV0P0|gen|1|18|2|6|2|8:3:1:16,16:3:1:15
#P08PJRQU0|Larry|2|18|2|6|3|30:3:3:12,1:3:0:17
#GQJUGLQRQ|stage6yo|3|17|2|6|6|1:3:3:17,2:3:3:17
#GGCJP909Q|Anik the great|4|17|0|0|0|
#209J8J0RL|Big Steppa|5|16|2|5|3|5:2:0:16,6:3:3:16
#G0VGRUCC|SwiftyKinja|6|16|2|6|6|3:3:3:16,7:3:3:16
#L9JGLLYQ|Mason|7|16|2|6|2|14:3:1:15,15:3:1:15
#UCP22QCU|Jaier_Kid|8|16|1|3|3|11:3:3:16
#9V9QUCLJV|@INSTAGRAM|9|16|2|6|0|1:3:0:17,2:3:0:17
#GV80Y9L0Y|studkiller|10|16|2|6|6|10:3:3:16,9:3:3:16
#RQCJR8JV|SurgeGold|11|16|2|5|0|1:2:0:17,2:3:0:17
#GV088PV02|roham|12|16|2|6|6|12:3:3:16,13:3:3:15
#QP0CU0UC8|stage5yo|13|15|1|3|1|5:3:1:16
#8J2V8998|DE1|14|15|2|4|4|5:2:2:16,8:2:2:16
#2J9GYQRYC|Jac|15|15|0|0|0|
#LV29URQLP|tiger king|16|15|2|5|5|15:2:2:15,23:3:3:15
#GRRYCUJP8|crimpo|17|15|2|6|6|17:3:3:15,4:3:3:16
#YLGQ20LP8|Brodie|18|15|2|4|4|16:2:2:15,14:2:2:15
#Q9UJG0RJP|Sumairu|19|15|2|3|1|20:1:1:14,16:2:0:15
#LGJ9RC9Y9|Halid #1|20|15|2|5|0|1:2:0:17,2:3:0:17
#PGLV2YQC|Kizaru|21|15|2|6|5|21:3:3:14,20:3:2:14
#GJLRURGC2|Cole|22|15|2|6|6|18:3:3:15,19:3:3:15
#PRCQVCCV2|Brandon|23|15|2|4|4|25:3:3:14,26:1:1:13
#YVCJC0VCQ|Marrow|24|14|2|6|6|24:3:3:14,22:3:3:14
#GRGGPPQ8J|Pam from HR|25|14|2|5|3|27:3:3:13,17:2:0:15
#8L9J0R2QJ|SWAGMUFFIN90|26|14|2|2|0|1:1:0:17,2:1:0:17
#QLYP90RPV|Ste|27|14|1|3|2|26:3:2:13
#QUJLUR02G|UNSTOPPABLE ADI|28|13|2|6|6|28:3:3:13,29:3:3:13
#R02R82YG9|DandyPickle|29|13|0|0|0|
#98VGCVCCC|Tretor|30|13|0|0|0|
"""),

("729030815","7/29/26","ALIN","20v20","""
#QL8CV0P0|gen|1|18|2|5|4|1:2:2:18,10:3:2:15
#GQJUGLQRQ|stage6yo|2|17|2|6|4|1:3:1:18,12:3:3:15
#209J8J0RL|Big Steppa|3|16|2|6|6|9:3:3:16,7:3:3:16
#L9JGLLYQ|Mason|4|16|2|6|6|2:3:3:17,3:3:3:16
#9V9QUCLJV|@INSTAGRAM|5|16|2|6|6|11:3:3:15,13:3:3:15
#RQCJR8JV|SurgeGold|6|16|2|4|0|1:1:0:18,2:3:0:17
#G0VGRUCC|SwiftyKinja|7|16|2|5|5|4:3:3:16,5:2:2:17
#GV088PV02|roham|8|16|2|3|3|8:2:2:15,10:1:1:15
#GV80Y9L0Y|studkiller|9|16|2|6|6|14:3:3:15,15:3:3:15
#QP0CU0UC8|stage5yo|10|15|2|4|0|1:1:0:18,18:3:0:15
#8J2V8998|DE1|11|15|2|5|1|5:3:1:17,1:2:0:18
#2J9GYQRYC|Jac|12|15|2|6|0|20:3:0:15,19:3:0:14
#YLGQ20LP8|Brodie|13|15|2|4|0|8:1:0:15,7:3:0:16
#LGJ9RC9Y9|Halid #1|14|15|2|4|0|1:1:0:18,2:3:0:17
#GRRYCUJP8|crimpo|15|15|2|6|4|8:3:1:15,6:3:3:16
#PGLV2YQC|Kizaru|16|15|2|6|6|16:3:3:15,17:3:3:16
#GRGGPPQ8J|Pam from HR|17|14|1|3|3|18:3:3:15
#8L9J0R2QJ|SWAGMUFFIN90|18|14|2|1|0|3:1:0:16,2:0:0:17
#QLYP90RPV|Ste|19|14|0|0|0|
#QUJLUR02G|UNSTOPPABLE ADI|20|13|2|6|6|20:3:3:15,19:3:3:14
"""),

("727011602","7/27/26","初心者大歓迎","20v20","""
#QL8CV0P0|gen|1|18|2|6|6|3:3:3:17,4:3:3:16
#209J8J0RL|Big Steppa|2|16|2|5|3|1:3:3:16,7:2:0:15
#9V9QUCLJV|@INSTAGRAM|3|16|2|5|0|1:2:0:16,2:3:0:16
#G0VGRUCC|SwiftyKinja|4|16|2|5|3|2:2:2:16,7:3:1:15
#RQCJR8JV|SurgeGold|5|16|2|6|0|1:3:0:16,2:3:0:16
#GV80Y9L0Y|studkiller|6|15|2|6|6|6:3:3:15,5:3:3:15
#GV088PV02|roham|7|16|2|4|4|7:2:2:15,8:2:2:15
#8J2V8998|DE1|8|15|2|5|1|8:3:1:15,2:2:0:16
#2J9GYQRYC|Jac|9|15|1|3|1|17:3:1:14
#LGJ9RC9Y9|Halid #1|10|15|2|5|5|9:3:3:15,10:2:2:15
#GRRYCUJP8|crimpo|11|15|2|6|4|11:3:3:15,2:3:1:16
#GJLRURGC2|Cole|12|15|2|6|6|12:3:3:15,13:3:3:15
#PGLV2YQC|Kizaru|13|15|2|6|2|10:3:1:15,14:3:1:15
#GRGGPPQ8J|Pam from HR|14|14|2|5|1|16:3:1:14,17:2:0:14
#GJ20RJ8RP|arius67'|15|14|2|4|3|15:3:3:14,3:1:0:17
#8L9J0R2QJ|SWAGMUFFIN90|16|14|2|4|0|17:2:0:14,1:2:0:16
#QLYP90RPV|Ste|17|14|2|6|6|19:3:3:16,18:3:3:14
#QUJLUR02G|UNSTOPPABLE ADI|18|13|2|4|4|16:2:2:14,14:2:2:15
#R02R82YG9|DandyPickle|19|13|2|5|5|20:3:3:12,17:2:2:14
#QUQ0RUG29|rinz|20|12|0|0|0|
"""),

("723145722","7/23/26","UTTARKHAN KING","20v20","""
#QL8CV0P0|gen|1|17|2|4|4|4:3:3:16,5:1:1:17
#GQJUGLQRQ|stage6yo|2|17|2|6|6|3:3:3:17,6:3:3:16
#209J8J0RL|Big Steppa|3|16|2|6|6|1:3:3:16,2:3:3:16
#9V9QUCLJV|@INSTAGRAM|4|16|2|6|0|20:3:0:12,19:3:0:13
#G0VGRUCC|SwiftyKinja|5|16|2|5|3|10:2:0:15,12:3:3:15
#QP0CU0UC8|stage5yo|6|15|2|6|5|7:3:3:16,5:3:2:17
#GV80Y9L0Y|studkiller|7|15|2|6|1|10:3:1:15,1:3:0:16
#R00L0CY9C|MiniPekka|8|15|2|5|3|14:3:3:16,10:2:0:15
#8J2V8998|DE1|9|15|2|6|6|8:3:3:16,9:3:3:15
#GV088PV02|roham|10|16|2|5|5|10:2:2:15,11:3:3:15
#RQCJR8JV|SurgeGold|11|15|2|3|0|1:2:0:16,2:1:0:16
#GRRYCUJP8|crimpo|12|15|2|5|0|2:2:0:16,1:3:0:16
#PGLV2YQC|Kizaru|13|15|2|6|3|13:3:3:15,20:3:0:12
#GRGGPPQ8J|Pam from HR|14|14|2|5|3|16:3:3:15,10:2:0:15
#GJ20RJ8RP|arius67'|15|14|2|5|3|15:3:3:14,10:2:0:15
#8L9J0R2QJ|SWAGMUFFIN90|16|14|2|3|0|1:1:0:16,3:2:0:17
#QLYP90RPV|Ste|17|14|0|0|0|
#PRCQVCCV2|Brandon|18|15|2|6|6|18:3:3:13,17:3:3:13
#QLLPQV8VJ|uhlisuh|19|13|2|6|1|19:3:1:13,20:3:0:12
#R02R82YG9|DandyPickle|20|13|2|5|5|20:3:3:12,19:2:2:13
"""),

("720185212","7/20/26","Mashhad 051","25v25","""
#QL8CV0P0|gen|1|17|2|6|6|1:3:3:18,2:3:3:17
#GGRJCJC0U|The Black Pearl|2|17|2|6|6|3:3:3:17,14:3:3:16
#GQJUGLQRQ|stage6yo|3|17|2|6|0|1:3:0:18,2:3:0:17
#209J8J0RL|Big Steppa|4|16|2|6|0|1:3:0:18,2:3:0:17
#82G8C2YJ9|Slime|5|16|2|6|6|8:3:3:15,10:3:3:15
#9V9QUCLJV|@INSTAGRAM|6|16|2|6|0|1:3:0:18,2:3:0:17
#G0VGRUCC|SwiftyKinja|7|16|2|6|6|4:3:3:16,5:3:3:16
#QP0CU0UC8|stage5yo|8|15|2|6|0|1:3:0:18,2:3:0:17
#GV80Y9L0Y|studkiller|9|15|2|6|6|9:3:3:15,6:3:3:17
#R00L0CY9C|MiniPekka|10|15|2|6|4|12:3:3:15,15:3:1:15
#2J9GYQRYC|Jac|11|15|2|3|0|6:2:0:17,2:1:0:17
#8J2V8998|DE1|12|15|2|6|6|11:3:3:16,7:3:3:15
#RQCJR8JV|SurgeGold|13|15|2|5|3|13:3:3:15,1:2:0:18
#LGJ9RC9Y9|Halid #1|14|15|2|5|0|1:2:0:18,2:3:0:17
#GRRYCUJP8|crimpo|15|15|2|6|0|4:3:0:16,3:3:0:17
#GV088PV02|roham|16|15|2|6|6|16:3:3:15,21:3:3:15
#PGLV2YQC|Kizaru|17|15|2|5|3|17:3:3:15,18:2:0:15
#YLGQ20LP8|Brodie|18|15|2|3|3|18:2:2:15,15:1:1:15
#GJLRURGC2|Cole|19|14|2|6|6|19:3:3:15,22:3:3:14
#YVCJC0VCQ|Marrow|20|14|2|6|6|20:3:3:14,23:3:3:14
#GJ20RJ8RP|arius67'|21|14|2|5|2|15:2:1:15,18:3:1:15
#8L9J0R2QJ|SWAGMUFFIN90|22|14|2|3|0|3:2:0:17,2:1:0:17
#QLYP90RPV|Ste|23|14|1|3|0|22:3:0:14
#QUJLUR02G|UNSTOPPABLE ADI|24|13|2|6|6|24:3:3:12,25:3:3:10
#R02R82YG9|DandyPickle|25|13|2|6|0|25:3:0:10,24:3:0:12
"""),

("718192347","7/18/26","iran66","25v25","""
#QL8CV0P0|gen|1|17|2|4|0|1:2:0:18,2:2:0:17
#GGRJCJC0U|The Black Pearl|2|17|2|6|6|2:3:3:17,3:3:3:17
#GQJUGLQRQ|stage6yo|3|17|2|6|0|1:3:0:18,2:3:0:17
#209J8J0RL|Big Steppa|4|16|2|6|0|1:3:0:18,2:3:0:17
#82G8C2YJ9|Slime|5|16|2|6|3|7:3:3:16,4:3:0:17
#9V9QUCLJV|@INSTAGRAM|6|16|2|6|6|6:3:3:17,1:3:3:18
#G0VGRUCC|SwiftyKinja|7|16|2|6|6|4:3:3:17,5:3:3:16
#QP0CU0UC8|stage5yo|8|15|2|2|0|1:1:0:18,2:1:0:17
#GV80Y9L0Y|studkiller|9|15|2|6|6|9:3:3:15,13:3:3:17
#R00L0CY9C|MiniPekka|10|15|2|5|0|5:2:0:16,4:3:0:17
#2J9GYQRYC|Jac|11|15|0|0|0|
#8J2V8998|DE1|12|15|2|5|3|10:3:3:15,1:2:0:18
#RQCJR8JV|SurgeGold|13|15|2|5|0|1:2:0:18,2:3:0:17
#LGJ9RC9Y9|Halid #1|14|15|2|6|4|14:3:1:15,12:3:3:15
#GRRYCUJP8|crimpo|15|15|2|6|4|11:3:1:15,8:3:3:15
#GV088PV02|roham|16|15|2|6|6|16:3:3:17,17:3:3:16
#PGLV2YQC|Kizaru|17|15|2|6|3|22:3:3:13,17:3:0:16
#YLGQ20LP8|Brodie|18|15|2|4|4|14:2:2:15,11:2:2:15
#GJLRURGC2|Cole|19|14|2|5|3|15:3:3:17,14:2:0:15
#YVCJC0VCQ|Marrow|20|14|2|6|6|20:3:3:15,18:3:3:14
#8L9J0R2QJ|SWAGMUFFIN90|21|14|0|0|0|
#GJ20RJ8RP|arius67'|22|14|2|6|6|19:3:3:15,21:3:3:13
#QLYP90RPV|Ste|23|13|0|0|0|
#PRCQVCCV2|Brandon|24|13|2|6|3|23:3:3:15,25:3:0:13
#QUJLUR02G|UNSTOPPABLE ADI|25|13|2|6|6|25:3:3:13,24:3:3:13
"""),

("716193148","7/16/26","MAHAKAL","25v25","""
#QL8CV0P0|gen|1|17|2|5|5|2:3:3:18,1:2:2:18
#GQJUGLQRQ|stage6yo|2|17|2|5|0|1:2:0:18,2:3:0:18
#209J8J0RL|Big Steppa|3|16|2|5|0|3:3:0:17,2:2:0:18
#82G8C2YJ9|Slime|4|16|2|6|6|6:3:3:15,10:3:3:15
#9V9QUCLJV|@INSTAGRAM|5|16|2|6|4|3:3:3:17,1:3:1:18
#G0VGRUCC|SwiftyKinja|6|16|2|6|6|4:3:3:16,5:3:3:15
#QP0CU0UC8|stage5yo|7|15|2|5|0|1:2:0:18,3:3:0:17
#GV80Y9L0Y|studkiller|8|15|2|6|6|8:3:3:15,14:3:3:17
#R00L0CY9C|MiniPekka|9|15|2|6|6|9:3:3:15,7:3:3:16
#2J9GYQRYC|Jac|10|15|2|6|4|11:3:1:15,24:3:3:11
#8J2V8998|DE1|11|15|2|3|0|2:1:0:18,1:2:0:18
#RQCJR8JV|SurgeGold|12|15|2|4|3|12:3:3:15,1:1:0:18
#GRRYCUJP8|crimpo|13|15|2|4|1|13:3:1:15,1:1:0:18
#GV088PV02|roham|14|15|2|3|0|1:1:0:18,3:2:0:17
#YLGQ20LP8|Brodie|15|15|2|5|5|15:3:3:15,11:2:2:15
#PGLV2YQC|Kizaru|16|15|2|6|3|16:3:3:14,17:3:0:16
#GJLRURGC2|Cole|17|14|2|6|6|18:3:3:14,17:3:3:16
#GRGGPPQ8J|Pam from HR|18|14|2|5|5|21:3:3:13,13:2:2:15
#YVCJC0VCQ|Marrow|19|14|2|6|6|19:3:3:14,20:3:3:14
#8L9J0R2QJ|SWAGMUFFIN90|20|14|0|0|0|
#R0GCPRLPL|jj|21|13|0|0|0|
#QLYP90RPV|Ste|22|13|1|3|3|25:3:3:10
#QUJLUR02G|UNSTOPPABLE ADI|23|13|2|6|6|23:3:3:12,22:3:3:13
#R02R82YG9|DandyPickle|24|13|2|6|0|24:3:0:11,23:3:0:12
#QUQ0RUG29|rinz|25|12|0|0|0|
"""),

("716183637","7/16/26","MAHAKAL","25v25","""
#QL8CV0P0|gen|1|17|0|0|0|
#GQJUGLQRQ|stage6yo|2|17|0|0|0|
#209J8J0RL|Big Steppa|3|16|0|0|0|
#82G8C2YJ9|Slime|4|16|0|0|0|
#9V9QUCLJV|@INSTAGRAM|5|16|0|0|0|
#G0VGRUCC|SwiftyKinja|6|16|0|0|0|
#QP0CU0UC8|stage5yo|7|15|0|0|0|
#GV80Y9L0Y|studkiller|8|15|0|0|0|
#R00L0CY9C|MiniPekka|9|15|0|0|0|
#2J9GYQRYC|Jac|10|15|0|0|0|
#8J2V8998|DE1|11|15|0|0|0|
#RQCJR8JV|SurgeGold|12|15|0|0|0|
#GRRYCUJP8|crimpo|13|15|0|0|0|
#GV088PV02|roham|14|15|0|0|0|
#YLGQ20LP8|Brodie|15|15|0|0|0|
#PGLV2YQC|Kizaru|16|15|0|0|0|
#GJLRURGC2|Cole|17|14|0|0|0|
#GRGGPPQ8J|Pam from HR|18|14|0|0|0|
#YVCJC0VCQ|Marrow|19|14|0|0|0|
#8L9J0R2QJ|SWAGMUFFIN90|20|14|0|0|0|
#R0GCPRLPL|jj|21|13|0|0|0|
#QLYP90RPV|Ste|22|13|0|0|0|
#QUJLUR02G|UNSTOPPABLE ADI|23|13|0|0|0|
#R02R82YG9|DandyPickle|24|13|0|0|0|
#QUQ0RUG29|rinz|25|12|0|0|0|
"""),

("714182316","7/14/26","KOLKATA BOYS","20v20","""
#QYLP02CJ0|Hoosierdaddy|1|18|2|5|3|20:3:3:11,13:2:0:15
#QL8CV0P0|gen|2|17|2|6|2|12:3:1:15,13:3:1:15
#GQJUGLQRQ|stage6yo|3|17|2|6|6|1:3:3:18,2:3:3:17
#209J8J0RL|Big Steppa|4|16|2|6|2|5:3:1:16,10:3:1:15
#82G8C2YJ9|Slime|5|16|2|3|0|3:1:0:17,2:2:0:17
#9V9QUCLJV|@INSTAGRAM|6|16|2|6|6|4:3:3:16,3:3:3:17
#GV80Y9L0Y|studkiller|7|15|2|6|6|7:3:3:15,14:3:3:15
#R00L0CY9C|MiniPekka|8|15|2|5|5|9:3:3:15,5:2:2:16
#8J2V8998|DE1|9|15|2|6|6|6:3:3:16,8:3:3:15
#RQCJR8JV|SurgeGold|10|15|2|2|0|1:1:0:18,2:1:0:17
#GRRYCUJP8|crimpo|11|15|2|4|0|3:2:0:17,2:2:0:17
#YLGQ20LP8|Brodie|12|15|2|5|5|11:3:3:15,10:2:2:15
#8G8QL98YV|StopImAsianBro|13|15|2|4|4|13:2:2:15,12:2:2:15
#GJLRURGC2|Cole|14|14|2|6|6|15:3:3:14,17:3:3:14
#GRGGPPQ8J|Pam from HR|15|14|1|2|2|16:2:2:14
#YVCJC0VCQ|Marrow|16|14|2|5|0|19:3:0:12,16:2:0:14
#8L9J0R2QJ|SWAGMUFFIN90|17|14|2|3|0|1:1:0:18,2:2:0:17
#QLYP90RPV|Ste|18|13|1|3|1|16:3:1:14
#QUJLUR02G|UNSTOPPABLE ADI|19|13|2|6|6|19:3:3:12,18:3:3:13
#QUQ0RUG29|rinz|20|12|1|3|0|20:3:0:11
"""),

("714174606","7/14/26","KOLKATA BOYS","20v20","""
#QYLP02CJ0|Hoosierdaddy|1|18|0|0|0|
#QL8CV0P0|gen|2|17|0|0|0|
#GQJUGLQRQ|stage6yo|3|17|0|0|0|
#209J8J0RL|Big Steppa|4|16|0|0|0|
#82G8C2YJ9|Slime|5|16|0|0|0|
#9V9QUCLJV|@INSTAGRAM|6|16|0|0|0|
#GV80Y9L0Y|studkiller|7|15|0|0|0|
#R00L0CY9C|MiniPekka|8|15|0|0|0|
#8J2V8998|DE1|9|15|0|0|0|
#RQCJR8JV|SurgeGold|10|15|0|0|0|
#GRRYCUJP8|crimpo|11|15|0|0|0|
#YLGQ20LP8|Brodie|12|15|0|0|0|
#8G8QL98YV|StopImAsianBro|13|15|0|0|0|
#GJLRURGC2|Cole|14|14|0|0|0|
#GRGGPPQ8J|Pam from HR|15|14|0|0|0|
#YVCJC0VCQ|Marrow|16|14|0|0|0|
#8L9J0R2QJ|SWAGMUFFIN90|17|14|0|0|0|
#QLYP90RPV|Ste|18|13|0|0|0|
#QUJLUR02G|UNSTOPPABLE ADI|19|13|0|0|0|
#QUQ0RUG29|rinz|20|12|0|0|0|
"""),

("712134433","7/12/26","MFC WARIORR","20v20","""
#QYLP02CJ0|Hoosierdaddy|1|18|2|5|5|4:3:3:16,5:2:2:16
#QL8CV0P0|gen|2|17|2|6|6|2:3:3:17,3:3:3:17
#GQJUGLQRQ|stage6yo|3|17|2|5|3|19:3:3:12,1:2:0:17
#QCUCLPPJV|Gr8Conqueror|4|17|2|6|2|5:3:1:16,6:3:1:16
#9V9QUCLJV|@INSTAGRAM|5|16|2|6|6|7:3:3:16,1:3:3:17
#G0VGRUCC|SwiftyKinja|6|16|2|5|5|6:2:2:16,8:3:3:17
#R00L0CY9C|MiniPekka|7|15|2|5|0|7:2:0:16,8:3:0:17
#8J2V8998|DE1|8|15|2|6|2|12:3:1:14,14:3:1:14
#2J9GYQRYC|Jac|9|15|1|2|0|1:2:0:17
#RQCJR8JV|SurgeGold|10|15|2|4|0|1:2:0:17,2:2:0:17
#GRRYCUJP8|crimpo|11|15|2|6|6|9:3:3:15,10:3:3:17
#YLGQ20LP8|Brodie|12|15|2|5|5|12:2:2:14,11:3:3:15
#8G8QL98YV|StopImAsianBro|13|15|2|5|5|13:3:3:16,14:2:2:14
#GRGGPPQ8J|Pam from HR|14|14|1|3|3|18:3:3:13
#YVCJC0VCQ|Marrow|15|14|2|3|3|15:3:3:15,14:0:0:14
#R0GCPRLPL|jj|16|13|0|0|0|
#QLYP90RPV|Ste|17|13|2|6|6|16:3:3:13,17:3:3:15
#QUJLUR02G|UNSTOPPABLE ADI|18|13|2|6|0|17:3:0:15,19:3:0:12
#R02R82YG9|DandyPickle|19|13|2|6|0|19:3:0:12,18:3:0:13
#QUQ0RUG29|rinz|20|12|1|3|3|20:3:3:11
"""),

("917412071","7/9/26","IRAN VIKINGS","30v30","""
#QL8CV0P0|gen|2|17|1|3|3|1:3:3:18
#QCUCLPPJV|Gr8Conqueror|3|17|1|3|3|2:3:3:18
#GQJUGLQRQ|stage6yo|4|17|1|3|3|3:3:3:18
#209J8J0RL|Big Steppa|5|16|1|2|2|4:2:2:18
#82G8C2YJ9|Slime|6|16|1|2|2|5:2:2:18
#Y0UUGPRRU|Americanpatriot|8|16|1|2|2|6:2:2:18
#9V9QUCLJV|@INSTAGRAM|9|16|1|3|3|7:3:3:18
#G0VGRUCC|SwiftyKinja|10|16|1|3|3|8:3:3:18
#QP0CU0UC8|stage5yo|11|15|1|2|2|9:2:2:18
#GV80Y9L0Y|studkiller|12|15|1|2|2|10:2:2:18
#RQCJR8JV|SurgeGold|13|15|1|2|2|11:2:2:17
#R00L0CY9C|MiniPekka|14|15|1|3|3|12:3:3:17
#2J9GYQRYC|Jac|15|15|1|3|3|29:3:3:12
#8J2V8998|DE1|16|15|1|3|3|14:3:3:15
#8G8QL98YV|StopImAsianBro|17|15|1|2|2|15:2:2:15
#GRRYCUJP8|crimpo|18|15|1|3|3|16:3:3:16
#GV088PV02|roham|19|15|1|2|2|18:2:2:15
#LGJ9RC9Y9|Halid #1|20|14|1|2|2|19:2:2:16
#PGLV2YQC|Kizaru|21|14|1|3|3|20:3:3:15
#GJLRURGC2|Cole|22|14|1|3|3|21:3:3:14
#GRGGPPQ8J|Pam from HR|23|14|1|2|2|22:2:2:14
#Q9UJG0RJP|Sumairu|24|14|1|3|3|24:3:3:14
#YLGQ20LP8|Brodie|25|14|1|3|3|25:3:3:14
#YVCJC0VCQ|Marrow|26|14|1|3|3|26:3:3:14
#8L9J0R2QJ|SWAGMUFFIN90|27|14|1|3|3|28:3:3:12
#GJ20RJ8RP|arius67'|29|14|1|3|3|13:3:3:16
#PRCQVCCV2|Brandon|34|13|1|3|3|30:3:3:12
#QLLPQV8VJ|uhlisuh|36|13|1|2|2|31:2:2:12
#QUJLUR02G|UNSTOPPABLE ADI|37|13|1|3|3|32:3:3:12
#QUQ0RUG29|rinz|39|12|1|3|3|33:3:3:11
""", False, True),

("817171029","7/8/26","КАЙФУН - ТАЙФУН","30v30","""
#QL8CV0P0|gen|2|17|1|1|1|1:1:1:18
#QCUCLPPJV|Gr8Conqueror|3|17|1|3|3|2:3:3:18
#GQJUGLQRQ|stage6yo|4|17|1|3|3|3:3:3:18
#209J8J0RL|Big Steppa|5|16|1|3|3|4:3:3:17
#82G8C2YJ9|Slime|6|16|1|3|3|5:3:3:17
#Y0UUGPRRU|Americanpatriot|8|16|1|2|2|6:2:2:17
#9V9QUCLJV|@INSTAGRAM|9|16|1|3|3|7:3:3:17
#G0VGRUCC|SwiftyKinja|10|16|1|2|2|8:2:2:18
#QP0CU0UC8|stage5yo|11|15|1|3|3|9:3:3:16
#GV80Y9L0Y|studkiller|12|15|1|3|3|10:3:3:15
#R00L0CY9C|MiniPekka|13|15|1|3|3|11:3:3:16
#RQCJR8JV|SurgeGold|14|15|1|3|3|12:3:3:16
#2J9GYQRYC|Jac|15|15|1|3|3|13:3:3:17
#8J2V8998|DE1|16|15|1|3|3|14:3:3:15
#8G8QL98YV|StopImAsianBro|17|15|1|2|2|15:2:2:15
#GV088PV02|roham|18|15|1|3|3|16:3:3:14
#GRRYCUJP8|crimpo|19|15|1|3|3|17:3:3:14
#LGJ9RC9Y9|Halid #1|20|14|1|3|3|18:3:3:14
#PGLV2YQC|Kizaru|21|14|1|3|3|19:3:3:15
#GJLRURGC2|Cole|22|14|1|3|3|20:3:3:14
#Q9UJG0RJP|Sumairu|23|14|1|3|3|21:3:3:14
#GRGGPPQ8J|Pam from HR|24|14|1|3|3|22:3:3:13
#YLGQ20LP8|Brodie|25|14|1|2|2|23:2:2:13
#YVCJC0VCQ|Marrow|26|14|1|3|3|24:3:3:13
#8L9J0R2QJ|SWAGMUFFIN90|28|14|1|2|2|25:2:2:13
#GJ20RJ8RP|arius67'|29|14|1|3|3|28:3:3:13
#PRCQVCCV2|Brandon|34|13|1|3|3|31:3:3:13
#R0RV2P0U0|Pharah|35|13|0|0|0|
#QLLPQV8VJ|uhlisuh|36|13|1|3|3|37:3:3:12
#QUJLUR02G|UNSTOPPABLE ADI|37|13|1|3|3|39:3:3:11
""", False, True),

("717165433","7/7/26","REQ","30v30","""
#QL8CV0P0|gen|2|17|1|3|3|1:3:3:18
#QCUCLPPJV|Gr8Conqueror|3|17|1|3|3|3:3:3:18
#GQJUGLQRQ|stage6yo|4|17|1|3|3|4:3:3:17
#209J8J0RL|Big Steppa|5|16|1|3|3|6:3:3:17
#82G8C2YJ9|Slime|6|16|1|3|3|7:3:3:17
#Y0UUGPRRU|Americanpatriot|8|16|1|3|3|9:3:3:16
#9V9QUCLJV|@INSTAGRAM|9|16|1|3|3|10:3:3:17
#G0VGRUCC|SwiftyKinja|10|15|1|2|2|11:2:2:16
#QP0CU0UC8|stage5yo|11|15|1|3|3|12:3:3:16
#GV80Y9L0Y|studkiller|12|15|1|3|3|14:3:3:18
#R00L0CY9C|MiniPekka|13|15|1|2|2|16:2:2:16
#8J2V8998|DE1|14|15|1|3|3|18:3:3:16
#RQCJR8JV|SurgeGold|15|15|1|3|3|19:3:3:16
#8G8QL98YV|StopImAsianBro|17|15|1|1|1|21:1:1:15
#GV088PV02|roham|18|15|1|2|2|22:2:2:15
#GRRYCUJP8|crimpo|19|14|1|3|3|24:3:3:15
#LGJ9RC9Y9|Halid #1|20|14|1|2|2|26:2:2:15
#PGLV2YQC|Kizaru|21|14|1|2|2|27:2:2:15
#GJLRURGC2|Cole|22|14|1|3|3|30:3:3:16
#Q9UJG0RJP|Sumairu|23|14|1|2|2|40:2:2:14
#GRGGPPQ8J|Pam from HR|24|14|1|2|2|34:2:2:14
#YLGQ20LP8|Brodie|25|14|1|3|3|35:3:3:14
#YVCJC0VCQ|Marrow|26|14|1|3|3|37:3:3:14
#8L9J0R2QJ|SWAGMUFFIN90|28|14|1|2|2|38:2:2:14
#GJ20RJ8RP|arius67'|29|14|1|3|3|32:3:3:15
#R0GCPRLPL|jj|33|13|0|0|0|
#PRCQVCCV2|Brandon|34|13|1|2|2|43:2:2:14
#QLLPQV8VJ|uhlisuh|35|13|1|1|1|44:1:1:13
#R0RV2P0U0|Pharah|36|13|0|0|0|
#QUJLUR02G|UNSTOPPABLE ADI|37|13|1|3|3|49:3:3:12
""", False, True),

("617080473","7/6/26","Royal","30v30","""
#QL8CV0P0|gen|2|17|1|3|3|21:3:3:17
#QCUCLPPJV|Gr8Conqueror|3|17|1|2|2|3:2:2:18
#GQJUGLQRQ|stage6yo|4|17|1|3|3|24:3:3:17
#209J8J0RL|Big Steppa|5|16|1|3|3|25:3:3:17
#82G8C2YJ9|Slime|6|16|1|2|2|26:2:2:17
#LC020U2Q|drybonez|7|16|1|2|2|27:2:2:17
#Y0UUGPRRU|Americanpatriot|8|16|1|3|3|29:3:3:17
#9V9QUCLJV|@INSTAGRAM|9|16|1|2|2|30:2:2:17
#G0VGRUCC|SwiftyKinja|10|15|1|3|3|31:3:3:17
#QP0CU0UC8|stage5yo|11|15|1|3|3|20:3:3:17
#GV80Y9L0Y|studkiller|12|15|1|2|2|33:2:2:17
#R00L0CY9C|MiniPekka|13|15|1|2|2|34:2:2:17
#8J2V8998|DE1|15|15|1|3|3|35:3:3:16
#RQCJR8JV|SurgeGold|16|15|1|2|2|37:2:2:16
#GV088PV02|roham|17|15|1|1|1|39:1:1:16
#GRRYCUJP8|crimpo|18|14|1|2|2|1:2:2:18
#8G8QL98YV|StopImAsianBro|19|15|1|2|2|22:2:2:17
#LGJ9RC9Y9|Halid #1|20|14|1|2|2|4:2:2:18
#GJLRURGC2|Cole|21|14|1|0|0|7:0:0:18
#Q9UJG0RJP|Sumairu|22|14|1|1|1|6:1:1:18
#PGLV2YQC|Kizaru|23|14|1|1|1|8:1:1:18
#GRGGPPQ8J|Pam from HR|24|14|0|0|0|
#YLGQ20LP8|Brodie|25|14|1|1|1|10:1:1:18
#YVCJC0VCQ|Marrow|26|14|1|1|1|11:1:1:18
#GJ20RJ8RP|arius67'|28|14|1|2|2|32:2:2:17
#8L9J0R2QJ|SWAGMUFFIN90|29|14|1|1|1|13:1:1:18
#QGRPYC928|⚡️LSWreckless⚡️|30|14|1|2|2|14:2:2:18
#QLYP90RPV|Ste|32|13|1|0|0|39:0:0:16
#PRCQVCCV2|Brandon|34|13|1|0|0|19:0:0:17
#R0RV2P0U0|Pharah|36|13|1|0|0|39:0:0:16
""", False, True),

("517075682","7/5/26","U6","30v30","""
#QL8CV0P0|gen|2|17|1|3|3|1:3:3:18
#QCUCLPPJV|Gr8Conqueror|3|17|1|2|2|2:2:2:18
#GQJUGLQRQ|stage6yo|4|17|1|2|2|4:2:2:17
#209J8J0RL|Big Steppa|5|16|1|3|3|5:3:3:17
#82G8C2YJ9|Slime|6|16|1|2|2|6:2:2:17
#LC020U2Q|drybonez|7|16|1|1|1|7:1:1:17
#Y0UUGPRRU|Americanpatriot|8|16|1|2|2|8:2:2:16
#9V9QUCLJV|@INSTAGRAM|9|16|1|1|1|9:1:1:16
#G0VGRUCC|SwiftyKinja|10|15|1|2|2|10:2:2:16
#QP0CU0UC8|stage5yo|11|15|1|3|3|12:3:3:17
#GV80Y9L0Y|studkiller|12|15|1|3|3|13:3:3:16
#R00L0CY9C|MiniPekka|13|15|1|3|3|14:3:3:16
#RQCJR8JV|SurgeGold|15|15|1|3|3|15:3:3:16
#8J2V8998|DE1|16|15|1|1|1|16:1:1:15
#GV088PV02|roham|17|15|1|2|2|17:2:2:15
#8G8QL98YV|StopImAsianBro|18|14|1|2|2|18:2:2:15
#GRRYCUJP8|crimpo|19|14|1|3|3|19:3:3:15
#LGJ9RC9Y9|Halid #1|20|14|1|2|2|21:2:2:15
#PGLV2YQC|Kizaru|22|14|1|3|3|22:3:3:15
#GRGGPPQ8J|Pam from HR|23|14|1|1|1|23:1:1:14
#GJLRURGC2|Cole|24|14|1|3|3|24:3:3:14
#YLGQ20LP8|Brodie|25|14|1|3|3|25:3:3:14
#GJ20RJ8RP|arius67'|28|14|1|3|3|26:3:3:14
#QGRPYC928|⚡️LSWreckless⚡️|30|14|0|0|0|
#QLYP90RPV|Ste|32|13|1|2|2|28:2:2:13
#R0GCPRLPL|jj|33|13|1|2|2|30:2:2:13
#PRCQVCCV2|Brandon|34|13|1|2|2|32:2:2:13
#QLLPQV8VJ|uhlisuh|35|13|1|2|2|33:2:2:13
#R0RV2P0U0|Pharah|36|13|1|3|3|34:3:3:12
#QUJLUR02G|UNSTOPPABLE ADI|37|13|1|3|3|35:3:3:12
""", False, True),

("417055717","7/4/26","CFC fighter","30v30","""
#QL8CV0P0|gen|2|17|1|3|3|1:3:3:18
#QCUCLPPJV|Gr8Conqueror|3|17|1|3|3|2:3:3:18
#GQJUGLQRQ|stage6yo|4|17|1|2|2|3:2:2:18
#209J8J0RL|Big Steppa|5|16|1|3|3|17:3:3:17
#82G8C2YJ9|Slime|6|16|1|2|2|5:2:2:18
#LC020U2Q|drybonez|7|16|1|2|2|6:2:2:18
#G0VGRUCC|SwiftyKinja|8|15|1|2|2|8:2:2:18
#QP0CU0UC8|stage5yo|9|15|1|3|3|9:3:3:18
#Y0UUGPRRU|Americanpatriot|10|16|1|1|1|10:1:1:18
#9V9QUCLJV|@INSTAGRAM|11|16|1|2|2|11:2:2:18
#R00L0CY9C|MiniPekka|12|15|1|2|2|12:2:2:18
#GV80Y9L0Y|studkiller|13|15|1|3|3|13:3:3:18
#2J9GYQRYC|Jac|14|15|0|0|0|
#RQCJR8JV|SurgeGold|15|15|1|2|2|15:2:2:18
#8J2V8998|DE1|16|15|1|2|2|4:2:2:18
#8G8QL98YV|StopImAsianBro|17|14|1|0|0|17:0:0:17
#GRRYCUJP8|crimpo|18|14|1|2|2|18:2:2:18
#LGJ9RC9Y9|Halid #1|19|14|1|2|2|19:2:2:18
#Q9UJG0RJP|Sumairu|20|14|1|2|2|20:2:2:17
#GRGGPPQ8J|Pam from HR|21|14|1|2|2|27:2:2:16
#GJLRURGC2|Cole|22|14|1|3|3|28:3:3:14
#PGLV2YQC|Kizaru|23|14|1|3|3|29:3:3:15
#YLGQ20LP8|Brodie|24|14|1|2|2|31:2:2:14
#GV088PV02|roham|25|15|1|3|3|32:3:3:15
#YVCJC0VCQ|Marrow|27|14|1|2|2|33:2:2:14
#GJ20RJ8RP|arius67'|28|14|1|3|3|34:3:3:15
#8L9J0R2QJ|SWAGMUFFIN90|29|14|0|0|0|
#QGRPYC928|⚡️LSWreckless⚡️|30|14|1|3|3|39:3:3:14
#QLYP90RPV|Ste|32|13|1|3|3|40:3:3:12
#R0RV2P0U0|Pharah|36|13|1|3|3|41:3:3:12
""", False, True),

("317054832","7/3/26","KP COC","30v30","""
#9Q2VLQL2R|Tomahawk|1|18|1|3|3|1:3:3:18
#QL8CV0P0|gen|2|17|1|3|3|2:3:3:18
#QCUCLPPJV|Gr8Conqueror|3|17|1|3|3|3:3:3:18
#GQJUGLQRQ|stage6yo|4|17|1|3|3|4:3:3:18
#209J8J0RL|Big Steppa|5|16|1|3|3|5:3:3:18
#82G8C2YJ9|Slime|6|16|1|1|1|6:1:1:18
#LC020U2Q|drybonez|7|16|1|2|2|7:2:2:18
#G0VGRUCC|SwiftyKinja|8|15|1|2|2|8:2:2:18
#QP0CU0UC8|stage5yo|9|15|1|3|3|9:3:3:18
#Y0UUGPRRU|Americanpatriot|10|15|1|2|2|10:2:2:18
#9V9QUCLJV|@INSTAGRAM|11|15|1|3|3|11:3:3:18
#GV80Y9L0Y|studkiller|12|15|1|2|2|12:2:2:18
#2J9GYQRYC|Jac|13|15|1|1|1|13:1:1:18
#R00L0CY9C|MiniPekka|14|15|1|2|2|14:2:2:18
#8J2V8998|DE1|15|15|1|2|2|15:2:2:18
#RQCJR8JV|SurgeGold|16|15|1|1|1|16:1:1:18
#8G8QL98YV|StopImAsianBro|17|14|1|1|1|17:1:1:18
#LGJ9RC9Y9|Halid #1|18|14|1|2|2|18:2:2:18
#GRRYCUJP8|crimpo|19|14|1|3|3|19:3:3:18
#Q9UJG0RJP|Sumairu|20|14|1|1|1|20:1:1:18
#GRGGPPQ8J|Pam from HR|21|14|1|1|1|21:1:1:18
#PGLV2YQC|Kizaru|22|14|1|2|2|22:2:2:18
#GJLRURGC2|Cole|23|14|1|2|2|23:2:2:18
#YLGQ20LP8|Brodie|24|14|1|1|1|24:1:1:18
#GV088PV02|roham|25|14|1|2|2|25:2:2:18
#YVCJC0VCQ|Marrow|27|14|1|2|2|26:2:2:18
#GJ20RJ8RP|arius67'|28|14|1|2|2|27:2:2:18
#8L9J0R2QJ|SWAGMUFFIN90|29|14|1|2|2|28:2:2:16
#QGRPYC928|⚡️LSWreckless⚡️|31|14|1|3|3|30:3:3:12
#QLYP90RPV|Ste|33|13|1|3|3|35:3:3:10
""", False, True),

("630192719","6/30/26","التبيع يوم عصفر","30v30","""
#9Q2VLQL2R|Tomahawk|1|18|2|6|6|1:3:3:18,2:3:3:18
#QL8CV0P0|gen|2|17|2|6|6|3:3:3:18,4:3:3:18
#QCUCLPPJV|Gr8Conqueror|3|17|2|6|3|5:3:1:16,13:3:2:14
#GQJUGLQRQ|stage6yo|4|16|2|3|0|1:1:0:18,2:2:0:18
#209J8J0RL|Big Steppa|5|16|2|6|6|24:3:3:13,26:3:3:13
#G0VGRUCC|SwiftyKinja|6|15|2|4|4|5:2:2:16,7:2:2:16
#QP0CU0UC8|stage5yo|7|15|2|6|4|29:3:1:13,30:3:3:11
#Y0UUGPRRU|Americanpatriot|8|15|2|6|6|8:3:3:15,6:3:3:16
#9V9QUCLJV|@INSTAGRAM|9|15|2|6|2|7:3:1:16,11:3:1:15
#GV80Y9L0Y|studkiller|10|15|2|6|6|10:3:3:15,9:3:3:15
#2J9GYQRYC|Jac|11|15|2|6|0|30:3:0:11,29:3:0:13
#8J2V8998|DE1|12|15|2|6|4|12:3:3:14,14:3:1:14
#8G8QL98YV|StopImAsianBro|13|14|2|5|5|14:2:2:14,15:3:3:14
#8290JCG8Y|BUILT DIFFERENT|14|14|0|0|0|
#GRRYCUJP8|crimpo|15|14|2|3|0|1:1:0:18,2:2:0:18
#R00L0CY9C|MiniPekka|16|15|2|6|3|25:3:3:13,11:3:0:15
#LGJ9RC9Y9|Halid #1|17|14|2|2|0|1:0:0:18,5:2:0:16
#GJLRURGC2|Cole|18|14|2|6|6|18:3:3:14,16:3:3:14
#PGLV2YQC|Kizaru|19|14|2|5|2|19:2:2:14,23:3:0:14
#GRGGPPQ8J|Pam from HR|20|14|1|2|2|20:2:2:14
#YLGQ20LP8|Brodie|21|14|2|4|4|21:3:3:14,13:1:1:14
#GV088PV02|roham|22|14|2|6|2|20:3:1:14,19:3:1:14
#GJ20RJ8RP|arius67'|23|14|2|5|5|23:3:3:14,11:2:2:15
#YVCJC0VCQ|Marrow|24|14|2|6|6|22:3:3:14,17:3:3:14
#8L9J0R2QJ|SWAGMUFFIN90|25|14|2|1|0|1:1:0:18,2:0:0:18
#R0GCPRLPL|jj|26|13|0|0|0|
#R0RV2P0U0|Pharah|27|13|1|3|0|30:3:0:11
#QUJLUR02G|UNSTOPPABLE ADI|28|13|2|6|6|28:3:3:13,27:3:3:13
#R02R82YG9|DandyPickle|29|13|1|2|2|29:2:2:13
#R22Q89CCU|Stevie Wonder|30|12|0|0|0|
"""),

("628163519","6/28/26","PINOY TAMBAYAN","35v35","""
#9Q2VLQL2R|Tomahawk|1|18|2|6|4|1:3:1:18,6:3:3:16
#QL8CV0P0|gen|2|17|2|6|6|2:3:3:17,3:3:3:18
#QCUCLPPJV|Gr8Conqueror|3|17|2|5|5|1:2:2:18,4:3:3:17
#GQJUGLQRQ|stage6yo|4|16|2|6|4|12:3:3:15,13:3:1:15
#99R8208U|SubZero|5|16|2|6|4|5:3:3:17,9:3:1:15
#209J8J0RL|Big Steppa|6|15|2|2|2|9:1:1:15,10:1:1:15
#QP0CU0UC8|stage5yo|7|15|2|6|6|7:3:3:15,8:3:3:15
#G0VGRUCC|SwiftyKinja|8|15|2|5|3|9:2:1:15,10:3:2:15
#Y0UUGPRRU|Americanpatriot|9|15|2|6|2|15:3:1:14,19:3:1:14
#9V9QUCLJV|@INSTAGRAM|10|15|1|3|1|21:3:1:14
#8J2V8998|DE1|11|15|2|5|3|13:2:2:15,14:3:1:15
#2J9GYQRYC|Jac|12|14|0|0|0|
#8290JCG8Y|BUILT DIFFERENT|13|14|2|5|5|35:3:3:12,26:2:2:14
#8G8QL98YV|StopImAsianBro|14|14|2|4|4|14:2:2:15,22:2:2:14
#LGJ9RC9Y9|Halid #1|15|14|2|3|0|21:2:0:14,1:1:0:18
#R00L0CY9C|MiniPekka|16|14|2|5|5|15:2:2:14,16:3:3:14
#GRRYCUJP8|crimpo|17|14|2|6|6|17:3:3:14,11:3:3:17
#9PCRUJ98|ZEROSUBS|18|14|2|6|4|18:3:3:14,20:3:1:14
#GJLRURGC2|Cole|19|14|2|4|0|19:3:0:14,10:1:0:15
#GRGGPPQ8J|Pam from HR|20|14|2|4|2|19:2:2:14,12:2:0:15
#PGLV2YQC|Kizaru|21|14|2|6|2|26:3:1:14,29:3:1:13
#YLGQ20LP8|Brodie|22|14|2|4|4|21:2:2:14,20:2:2:14
#GV088PV02|roham|23|14|2|6|4|23:3:3:14,22:3:1:14
#2C9JU8LU|Woot|24|14|0|0|0|
#YVCJC0VCQ|Marrow|25|14|2|6|6|25:3:3:14,24:3:3:14
#8L9J0R2QJ|SWAGMUFFIN90|26|13|2|1|0|3:1:0:18,5:0:0:17
#R0GCPRLPL|jj|27|13|1|2|0|21:2:0:14
#QLYP90RPV|Ste|28|13|2|6|6|28:3:3:14,27:3:3:13
#QLLPQV8VJ|uhlisuh|29|13|2|4|2|29:2:2:13,35:2:0:12
#QUJLUR02G|UNSTOPPABLE ADI|30|13|2|6|6|30:3:3:13,31:3:3:13
#R0RV2P0U0|Pharah|31|13|2|5|0|29:2:0:13,35:3:0:12
#R02R82YG9|DandyPickle|32|13|2|5|3|32:3:3:13,29:2:0:13
#R2GPPJ220|das|33|12|2|6|6|34:3:3:14,33:3:3:13
#R22Q89CCU|Stevie Wonder|34|12|2|3|0|21:2:0:14,3:1:0:18
#98VGCVCCC|Tretor|35|12|2|1|0|3:1:0:18,5:0:0:17
"""),

("626160035","6/26/26","80'ler 90'lar","30v30","""
#9Q2VLQL2R|Tomahawk|1|18|2|6|6|1:3:3:18,2:3:3:17
#QL8CV0P0|gen|2|17|2|5|3|5:2:0:16,10:3:3:15
#QCUCLPPJV|Gr8Conqueror|3|17|2|6|6|4:3:3:16,6:3:3:16
#GQJUGLQRQ|stage6yo|4|16|2|4|1|5:3:1:16,1:1:0:18
#QP0CU0UC8|stage5yo|5|15|2|6|6|8:3:3:15,9:3:3:15
#G0VGRUCC|SwiftyKinja|6|15|2|4|0|5:2:0:16,6:2:0:16
#Y0UUGPRRU|Americanpatriot|7|15|2|4|1|21:3:1:14,1:1:0:18
#9V9QUCLJV|@INSTAGRAM|8|15|2|5|5|3:3:3:16,5:2:2:16
#8J2V8998|DE1|9|15|2|6|2|11:3:1:15,7:3:1:15
#2J9GYQRYC|Jac|10|14|2|5|2|12:3:2:14,13:2:0:14
#GV80Y9L0Y|studkiller|11|14|2|4|4|12:1:1:14,15:3:3:14
#8290JCG8Y|BUILT DIFFERENT|12|14|0|0|0|
#8G8QL98YV|StopImAsianBro|13|14|2|4|4|13:2:2:14,11:2:2:15
#LGJ9RC9Y9|Halid #1|14|14|2|4|3|14:3:3:15,13:1:0:14
#R00L0CY9C|MiniPekka|15|14|2|5|1|13:3:1:14,11:2:0:15
#GRRYCUJP8|crimpo|16|14|2|4|0|4:2:0:16,5:2:0:16
#GJLRURGC2|Cole|17|14|2|6|6|16:3:3:14,17:3:3:14
#PGLV2YQC|Kizaru|18|14|2|6|4|18:3:3:14,26:3:1:13
#GRGGPPQ8J|Pam from HR|19|14|1|3|1|20:3:1:14
#YLGQ20LP8|Brodie|20|14|2|5|5|20:2:2:14,19:3:3:14
#2C9JU8LU|Woot|21|14|0|0|0|
#GJ20RJ8RP|arius67'|22|14|2|4|2|7:2:2:15,3:2:0:16
#YVCJC0VCQ|Marrow|23|14|2|6|6|23:3:3:13,22:3:3:13
#R0GCPRLPL|jj|24|13|2|2|0|21:1:0:14,13:1:0:14
#QLYP90RPV|Ste|25|13|2|5|5|24:3:3:13,21:2:2:14
#PRCQVCCV2|Brandon|26|13|2|5|2|26:2:2:13,28:3:0:13
#QUJLUR02G|UNSTOPPABLE ADI|27|13|2|6|6|27:3:3:13,25:3:3:13
#R0RV2P0U0|Pharah|28|13|2|5|2|28:2:2:13,30:3:0:14
#R02R82YG9|DandyPickle|29|13|2|6|4|29:3:3:13,30:3:1:14
#R2GPPJ220|das|30|12|2|5|3|30:2:2:14,28:3:1:13
"""),

("2322270300","6/23/26","only me.","30v30","""
#9Q2VLQL2R|Tomahawk|1|18|1|3|3|1:3:3:18
#QL8CV0P0|gen|2|17|1|2|2|2:2:2:18
#QCUCLPPJV|Gr8Conqueror|3|17|1|2|2|3:2:2:18
#GQJUGLQRQ|stage6yo|4|16|1|3|3|4:3:3:18
#99R8208U|SubZero|5|16|1|2|2|5:2:2:17
#LC020U2Q|drybonez|6|16|1|3|3|6:3:3:17
#209J8J0RL|Big Steppa|7|15|1|3|3|12:3:3:17
#QP0CU0UC8|stage5yo|8|15|1|3|3|13:3:3:15
#G0VGRUCC|SwiftyKinja|9|15|1|3|3|14:3:3:15
#Y0UUGPRRU|Americanpatriot|10|15|1|3|3|16:3:3:15
#9V9QUCLJV|@INSTAGRAM|11|15|1|3|3|17:3:3:17
#8J2V8998|DE1|12|15|1|3|3|18:3:3:16
#2J9GYQRYC|Jac|13|14|1|3|3|33:3:3:14
#GPLUYRQ9J|filet minion|15|14|1|3|3|24:3:3:15
#8G8QL98YV|StopImAsianBro|17|14|1|2|2|27:2:2:15
#GRRYCUJP8|crimpo|19|14|1|3|3|28:3:3:15
#Q9UJG0RJP|Sumairu|23|14|1|3|3|29:3:3:14
#GRGGPPQ8J|Pam from HR|25|14|1|2|2|30:2:2:14
#YLGQ20LP8|Brodie|27|14|1|2|2|31:2:2:14
#GJ20RJ8RP|arius67'|34|14|1|3|3|19:3:3:15
#8L9J0R2QJ|SWAGMUFFIN90|37|13|1|2|2|34:2:2:14
#R0GCPRLPL|jj|38|13|1|3|3|36:3:3:13
#YVCJC0VCQ|Marrow|39|13|1|3|3|37:3:3:14
#QLYP90RPV|Ste|40|13|1|3|3|39:3:3:12
#PRCQVCCV2|Brandon|41|13|1|3|3|40:3:3:12
#QLLPQV8VJ|uhlisuh|42|13|1|3|3|42:3:3:12
#QUJLUR02G|UNSTOPPABLE ADI|43|13|1|3|3|43:3:3:11
#R0RV2P0U0|Pharah|44|13|1|3|3|45:3:3:11
#PQ98J82PR|F16|45|13|1|3|3|46:3:3:9
#R02R82YG9|DandyPickle|46|13|1|3|3|47:3:3:9
""", False, True),

("2222262133","6/22/26","Invazion","30v30","""
#9Q2VLQL2R|Tomahawk|1|18|1|3|3|1:3:3:18
#QL8CV0P0|gen|2|17|1|3|3|2:3:3:16
#QCUCLPPJV|Gr8Conqueror|3|17|1|3|3|4:3:3:14
#GQJUGLQRQ|stage6yo|4|16|1|3|3|6:3:3:14
#99R8208U|SubZero|5|16|1|3|3|7:3:3:14
#LC020U2Q|drybonez|6|16|1|3|3|8:3:3:14
#209J8J0RL|Big Steppa|7|15|1|3|3|9:3:3:14
#G0VGRUCC|SwiftyKinja|9|15|1|3|3|12:3:3:14
#Y0UUGPRRU|Americanpatriot|10|15|1|3|3|13:3:3:14
#9V9QUCLJV|@INSTAGRAM|11|15|1|3|3|14:3:3:14
#8J2V8998|DE1|12|15|1|3|3|16:3:3:13
#2J9GYQRYC|Jac|13|14|1|3|3|27:3:3:13
#8G8QL98YV|StopImAsianBro|17|14|1|3|3|20:3:3:13
#9PCRUJ98|ZEROSUBS|18|14|1|3|3|21:3:3:13
#GRRYCUJP8|crimpo|19|14|1|3|3|22:3:3:13
#Q9UJG0RJP|Sumairu|22|14|1|3|3|24:3:3:13
#GJLRURGC2|Cole|25|14|1|3|3|26:3:3:13
#GJ20RJ8RP|arius67'|34|14|1|3|3|19:3:3:13
#R0GCPRLPL|jj|37|13|1|2|2|28:2:2:13
#8L9J0R2QJ|SWAGMUFFIN90|38|13|1|3|3|29:3:3:13
#YVCJC0VCQ|Marrow|39|13|1|3|3|31:3:3:13
#QLYP90RPV|Ste|40|13|1|3|3|32:3:3:13
#PRCQVCCV2|Brandon|41|13|1|2|2|34:2:2:13
#QLLPQV8VJ|uhlisuh|42|13|1|2|2|35:2:2:13
#QUJLUR02G|UNSTOPPABLE ADI|43|13|1|3|3|36:3:3:13
#R0RV2P0U0|Pharah|44|13|1|3|3|39:3:3:13
#PQ98J82PR|F16|45|13|1|3|3|42:3:3:12
#R02R82YG9|DandyPickle|46|13|1|2|2|43:2:2:12
#R2GPPJ220|das|47|12|1|3|3|44:3:3:12
#98VGCVCCC|Tretor|50|12|1|3|3|45:3:3:12
""", False, True),

("2122211763","6/21/26","حيدر الحنين","30v30","""
#9Q2VLQL2R|Tomahawk|1|18|1|3|3|1:3:3:17
#QL8CV0P0|gen|2|17|1|3|3|2:3:3:16
#QCUCLPPJV|Gr8Conqueror|3|17|1|3|3|3:3:3:16
#GQJUGLQRQ|stage6yo|4|16|1|3|3|4:3:3:16
#99R8208U|SubZero|5|16|1|3|3|6:3:3:16
#LC020U2Q|drybonez|6|16|1|2|2|7:2:2:16
#209J8J0RL|Big Steppa|7|15|1|3|3|8:3:3:16
#QP0CU0UC8|stage5yo|8|15|1|3|3|9:3:3:15
#G0VGRUCC|SwiftyKinja|9|15|1|3|3|10:3:3:15
#Y0UUGPRRU|Americanpatriot|10|15|1|3|3|11:3:3:15
#9V9QUCLJV|@INSTAGRAM|11|15|1|3|3|12:3:3:15
#8J2V8998|DE1|12|15|1|3|3|13:3:3:15
#2J9GYQRYC|Jac|13|14|1|2|2|31:2:2:14
#GV80Y9L0Y|studkiller|15|14|1|3|3|15:3:3:15
#9PCRUJ98|ZEROSUBS|16|14|1|3|3|16:3:3:15
#8G8QL98YV|StopImAsianBro|17|14|1|3|3|17:3:3:15
#GRRYCUJP8|crimpo|18|14|1|3|3|18:3:3:15
#LGJ9RC9Y9|Halid #1|19|14|1|1|1|19:1:1:15
#RQCJR8JV|SurgeGold|20|14|1|3|3|20:3:3:15
#R00L0CY9C|MiniPekka|21|14|1|3|3|21:3:3:15
#Q9UJG0RJP|Sumairu|22|14|1|3|3|22:3:3:15
#GRGGPPQ8J|Pam from HR|24|14|1|2|2|23:2:2:15
#GJLRURGC2|Cole|25|14|1|3|3|24:3:3:15
#PGLV2YQC|Kizaru|26|14|1|3|3|25:3:3:16
#YLGQ20LP8|Brodie|27|14|1|2|2|26:2:2:14
#QLPQC0GQ0|Loading…|28|14|1|2|2|27:2:2:14
#GGQLQLVCC|Good for you|30|14|1|2|2|28:2:2:14
#2C9JU8LU|Woot|31|14|0|0|0|
#GJ20RJ8RP|arius67'|34|14|1|3|3|14:3:3:15
#8L9J0R2QJ|SWAGMUFFIN90|38|13|1|3|3|34:3:3:14
""", False, True),

("2022183188","6/20/26","Anti pahlawan","30v30","""
#9Q2VLQL2R|Tomahawk|1|18|1|3|3|1:3:3:18
#QL8CV0P0|gen|2|17|1|3|3|2:3:3:18
#QCUCLPPJV|Gr8Conqueror|3|17|1|3|3|3:3:3:18
#GQJUGLQRQ|stage6yo|4|16|1|3|3|4:3:3:17
#99R8208U|SubZero|5|16|1|3|3|5:3:3:17
#LC020U2Q|drybonez|6|16|1|3|3|6:3:3:17
#209J8J0RL|Big Steppa|7|15|1|3|3|7:3:3:17
#QP0CU0UC8|stage5yo|8|15|1|3|3|8:3:3:16
#G0VGRUCC|SwiftyKinja|9|15|1|3|3|9:3:3:16
#Y0UUGPRRU|Americanpatriot|10|15|1|3|3|10:3:3:16
#9V9QUCLJV|@INSTAGRAM|11|15|1|3|3|13:3:3:15
#8J2V8998|DE1|12|15|1|3|3|14:3:3:16
#2J9GYQRYC|Jac|13|14|1|2|2|12:2:2:16
#GPLUYRQ9J|filet minion|14|14|1|2|2|15:2:2:14
#GV80Y9L0Y|studkiller|15|14|1|3|3|16:3:3:14
#9PCRUJ98|ZEROSUBS|16|14|1|3|3|18:3:3:14
#8G8QL98YV|StopImAsianBro|17|14|1|3|3|40:3:3:13
#GRRYCUJP8|crimpo|18|14|1|3|3|28:3:3:14
#LGJ9RC9Y9|Halid #1|19|14|1|3|3|31:3:3:14
#RQCJR8JV|SurgeGold|20|14|1|3|3|32:3:3:14
#R00L0CY9C|MiniPekka|22|14|1|3|3|39:3:3:15
#G99V98V2L|My name is...|23|14|1|2|2|21:2:2:14
#GJLRURGC2|Cole|24|14|1|3|3|41:3:3:13
#PGLV2YQC|Kizaru|26|14|1|3|3|42:3:3:13
#YLGQ20LP8|Brodie|27|14|1|3|3|43:3:3:13
#QLPQC0GQ0|Loading…|28|14|1|3|3|44:3:3:13
#GGQLQLVCC|Good for you|30|14|1|3|3|46:3:3:13
#2C9JU8LU|Woot|31|14|1|3|3|49:3:3:12
#GJ20RJ8RP|arius67'|35|14|1|3|3|47:3:3:13
#QGRPYC928|⚡️LSWreckless⚡️|36|13|1|3|3|50:3:3:11
""", False, True),

("1922165264","6/19/26","VALAR MORGULIS","30v30","""
#9Q2VLQL2R|Tomahawk|1|18|1|3|3|1:3:3:18
#QL8CV0P0|gen|2|17|1|3|3|2:3:3:16
#QCUCLPPJV|Gr8Conqueror|3|17|1|3|3|3:3:3:16
#GQJUGLQRQ|stage6yo|4|16|1|3|3|4:3:3:15
#99R8208U|SubZero|5|16|1|3|3|5:3:3:15
#209J8J0RL|Big Steppa|7|15|1|3|3|6:3:3:15
#9V9QUCLJV|@INSTAGRAM|11|15|1|3|3|7:3:3:14
#2J9GYQRYC|Jac|13|14|1|2|2|8:2:2:14
#GV80Y9L0Y|studkiller|15|14|1|3|3|9:3:3:14
#GRRYCUJP8|crimpo|17|14|1|3|3|10:3:3:14
#LGJ9RC9Y9|Halid #1|19|14|1|3|3|12:3:3:14
#RQCJR8JV|SurgeGold|20|14|1|1|1|13:1:1:14
#R00L0CY9C|MiniPekka|22|14|1|3|3|14:3:3:14
#GRGGPPQ8J|Pam from HR|24|14|0|0|0|
#GJLRURGC2|Cole|25|14|1|3|3|16:3:3:14
#PGLV2YQC|Kizaru|26|14|1|3|3|18:3:3:14
#YLGQ20LP8|Brodie|27|14|1|3|3|22:3:3:13
#GV088PV02|roham|29|14|1|2|2|23:2:2:13
#GJ20RJ8RP|arius67'|35|13|1|3|3|24:3:3:13
#QGRPYC928|⚡️LSWreckless⚡️|36|13|1|3|3|25:3:3:13
#8L9J0R2QJ|SWAGMUFFIN90|37|13|1|3|3|26:3:3:13
#QLYP90RPV|Ste|38|13|1|3|3|28:3:3:13
#R0GCPRLPL|jj|39|13|1|2|2|29:2:2:13
#YVCJC0VCQ|Marrow|40|13|1|3|3|31:3:3:13
#PRCQVCCV2|Brandon|41|13|1|3|3|32:3:3:13
#QLLPQV8VJ|uhlisuh|42|13|1|2|2|34:2:2:13
#QUJLUR02G|UNSTOPPABLE ADI|43|13|1|3|3|36:3:3:13
#R0RV2P0U0|Pharah|44|13|1|3|3|39:3:3:13
#PQ98J82PR|F16|45|13|1|3|3|42:3:3:13
#R02R82YG9|DandyPickle|46|13|1|3|3|43:3:3:13
""", False, True),

("1921492064","6/19/26","VALAR MORGULIS","30v30","""
#9Q2VLQL2R|Tomahawk|1|18|0|0|0|
#QL8CV0P0|gen|2|17|0|0|0|
#QCUCLPPJV|Gr8Conqueror|3|17|0|0|0|
#GQJUGLQRQ|stage6yo|4|16|0|0|0|
#99R8208U|SubZero|5|16|0|0|0|
#209J8J0RL|Big Steppa|7|15|0|0|0|
#9V9QUCLJV|@INSTAGRAM|11|15|0|0|0|
#2J9GYQRYC|Jac|13|14|0|0|0|
#GV80Y9L0Y|studkiller|15|14|0|0|0|
#GRRYCUJP8|crimpo|17|14|0|0|0|
#LGJ9RC9Y9|Halid #1|19|14|0|0|0|
#RQCJR8JV|SurgeGold|20|14|0|0|0|
#R00L0CY9C|MiniPekka|22|14|0|0|0|
#GRGGPPQ8J|Pam from HR|24|14|0|0|0|
#PGLV2YQC|Kizaru|26|14|0|0|0|
#YLGQ20LP8|Brodie|27|14|0|0|0|
#GV088PV02|roham|29|14|0|0|0|
#GG89UJ8G0|Kiromiga|33|14|0|0|0|
#GJ20RJ8RP|arius67'|35|13|0|0|0|
#QGRPYC928|⚡️LSWreckless⚡️|36|13|0|0|0|
#8L9J0R2QJ|SWAGMUFFIN90|37|13|0|0|0|
#QLYP90RPV|Ste|38|13|0|0|0|
#R0GCPRLPL|jj|39|13|0|0|0|
#YVCJC0VCQ|Marrow|40|13|0|0|0|
#PRCQVCCV2|Brandon|41|13|0|0|0|
#QLLPQV8VJ|uhlisuh|42|13|0|0|0|
#QUJLUR02G|UNSTOPPABLE ADI|43|13|0|0|0|
#R0RV2P0U0|Pharah|44|13|0|0|0|
#PQ98J82PR|F16|45|13|0|0|0|
#R02R82YG9|DandyPickle|46|13|0|0|0|
""", True, True),

("1821430171","6/18/26","The Microwave","30v30","""
#9Q2VLQL2R|Tomahawk|1|18|1|3|3|1:3:3:16
#QL8CV0P0|gen|2|17|1|3|3|2:3:3:16
#QCUCLPPJV|Gr8Conqueror|3|17|1|3|3|3:3:3:16
#GQJUGLQRQ|stage6yo|4|16|1|3|3|4:3:3:16
#99R8208U|SubZero|5|16|1|3|3|6:3:3:16
#LC020U2Q|drybonez|6|16|1|2|2|7:2:2:16
#209J8J0RL|Big Steppa|7|15|1|2|2|8:2:2:16
#QP0CU0UC8|stage5yo|8|15|1|3|3|9:3:3:16
#G0VGRUCC|SwiftyKinja|9|15|1|3|3|10:3:3:16
#Y0UUGPRRU|Americanpatriot|10|15|1|3|3|11:3:3:16
#9V9QUCLJV|@INSTAGRAM|11|15|1|3|3|12:3:3:16
#8J2V8998|DE1|12|15|1|3|3|13:3:3:17
#2J9GYQRYC|Jac|13|14|1|2|2|14:2:2:15
#GPLUYRQ9J|filet minion|14|14|1|2|2|15:2:2:15
#GV80Y9L0Y|studkiller|15|14|1|2|2|16:2:2:15
#9PCRUJ98|ZEROSUBS|16|14|1|3|3|17:3:3:15
#GRRYCUJP8|crimpo|17|14|1|2|2|18:2:2:15
#LGJ9RC9Y9|Halid #1|18|14|1|2|2|20:2:2:15
#8G8QL98YV|StopImAsianBro|19|14|1|2|2|21:2:2:15
#RQCJR8JV|SurgeGold|20|14|1|2|2|22:2:2:15
#Q9UJG0RJP|Sumairu|21|14|1|1|1|23:1:1:15
#R00L0CY9C|MiniPekka|22|14|1|2|2|27:2:2:14
#GJLRURGC2|Cole|24|14|1|3|3|29:3:3:14
#GRGGPPQ8J|Pam from HR|25|14|1|2|2|31:2:2:14
#PGLV2YQC|Kizaru|26|14|1|2|2|33:2:2:14
#QLPQC0GQ0|Loading…|27|14|1|2|2|34:2:2:14
#GV088PV02|roham|28|14|1|2|2|35:2:2:14
#YLGQ20LP8|Brodie|29|14|1|3|3|36:3:3:16
#2C9JU8LU|Woot|31|14|1|3|3|37:3:3:13
#GG89UJ8G0|Kiromiga|33|14|0|0|0|
""", False, True),

("1721425644","6/17/26","tu mama","30v30","""
#9Q2VLQL2R|Tomahawk|1|18|1|3|3|1:3:3:17
#QL8CV0P0|gen|2|17|1|3|3|2:3:3:16
#QCUCLPPJV|Gr8Conqueror|3|17|1|3|3|3:3:3:15
#GQJUGLQRQ|stage6yo|4|16|1|3|3|4:3:3:15
#99R8208U|SubZero|5|16|1|3|3|5:3:3:15
#LC020U2Q|drybonez|6|16|1|3|3|6:3:3:15
#209J8J0RL|Big Steppa|7|15|1|3|3|7:3:3:15
#QP0CU0UC8|stage5yo|8|15|1|3|3|8:3:3:15
#G0VGRUCC|SwiftyKinja|9|15|1|2|2|9:2:2:15
#Y0UUGPRRU|Americanpatriot|10|15|1|3|3|10:3:3:16
#9V9QUCLJV|@INSTAGRAM|11|15|1|3|3|11:3:3:15
#8J2V8998|DE1|12|15|1|3|3|12:3:3:15
#2J9GYQRYC|Jac|13|14|1|2|2|13:2:2:15
#GPLUYRQ9J|filet minion|14|14|1|3|3|14:3:3:15
#GV80Y9L0Y|studkiller|15|14|1|2|2|15:2:2:15
#GRRYCUJP8|crimpo|17|14|1|3|3|16:3:3:15
#8G8QL98YV|StopImAsianBro|18|14|1|1|1|17:1:1:15
#LGJ9RC9Y9|Halid #1|19|14|1|3|3|18:3:3:15
#RQCJR8JV|SurgeGold|20|14|1|3|3|19:3:3:15
#Q9UJG0RJP|Sumairu|21|14|1|3|3|20:3:3:15
#R00L0CY9C|MiniPekka|22|14|1|3|3|21:3:3:14
#GJLRURGC2|Cole|24|14|1|2|2|22:2:2:14
#GRGGPPQ8J|Pam from HR|25|14|1|3|3|23:3:3:15
#PGLV2YQC|Kizaru|26|14|1|3|3|24:3:3:15
#QLPQC0GQ0|Loading…|27|14|1|3|3|25:3:3:15
#2C9JU8LU|Woot|30|14|1|3|3|26:3:3:16
#YLGQ20LP8|Brodie|31|14|1|3|3|27:3:3:15
#GG89UJ8G0|Kiromiga|33|14|1|3|3|28:3:3:15
#GJ20RJ8RP|arius67'|35|13|1|3|3|29:3:3:13
#QGRPYC928|⚡️LSWreckless⚡️|36|13|1|3|3|30:3:3:13
""", False, True),

("615011039","6/15/26","Orange Juice","30v30","""
#QL8CV0P0|gen|1|17|2|6|6|3:3:3:17,7:3:3:15
#QCUCLPPJV|Gr8Conqueror|2|17|2|6|6|10:3:3:14,11:3:3:14
#GQJUGLQRQ|stage6yo|3|16|2|6|6|1:3:3:17,2:3:3:17
#209J8J0RL|Big Steppa|4|15|2|6|4|12:3:3:14,13:3:1:14
#G0VGRUCC|SwiftyKinja|5|15|2|6|6|6:3:3:15,4:3:3:17
#Y0UUGPRRU|Americanpatriot|6|15|2|6|4|5:3:3:16,16:3:1:14
#9V9QUCLJV|@INSTAGRAM|7|15|2|6|5|20:3:2:14,22:3:3:14
#8J2V8998|DE1|8|15|2|5|3|8:3:3:15,4:2:0:17
#GPLUYRQ9J|filet minion|9|14|2|6|3|9:3:3:14,7:3:0:15
#2J9GYQRYC|Jac|10|14|0|0|0|
#GRRYCUJP8|crimpo|11|14|2|2|0|2:1:0:17,1:1:0:17
#8G8QL98YV|StopImAsianBro|12|14|2|4|4|13:2:2:14,16:2:2:14
#LGJ9RC9Y9|Halid #1|13|14|2|3|0|1:1:0:17,2:2:0:17
#Q9UJG0RJP|Sumairu|14|14|2|6|6|14:3:3:14,15:3:3:14
#R00L0CY9C|MiniPekka|15|14|2|5|0|15:3:0:14,6:2:0:15
#GJLRURGC2|Cole|16|14|2|6|6|19:3:3:14,18:3:3:14
#GRGGPPQ8J|Pam from HR|17|14|2|3|0|17:3:0:15,16:0:0:14
#PGLV2YQC|Kizaru|18|14|2|6|6|17:3:3:15,23:3:3:15
#QLPQC0GQ0|Loading…|19|14|1|3|1|27:3:1:13
#2C9JU8LU|Woot|20|14|2|6|0|30:3:0:14,29:3:0:13
#YLGQ20LP8|Brodie|21|14|2|4|4|20:1:1:14,21:3:3:14
#GJ20RJ8RP|arius67'|22|13|2|5|0|4:3:0:17,7:2:0:15
#R0GCPRLPL|jj|23|13|2|5|5|28:3:3:13,27:2:2:13
#QLYP90RPV|Ste|24|13|1|3|0|21:3:0:14
#8L9J0R2QJ|SWAGMUFFIN90|25|13|2|1|0|2:0:0:17,5:1:0:16
#YVCJC0VCQ|Marrow|26|13|2|5|5|26:3:3:13,24:2:2:13
#QUJLUR02G|UNSTOPPABLE ADI|27|13|2|6|4|25:3:3:13,24:3:1:13
#R0RV2P0U0|Pharah|28|13|2|6|0|30:3:0:14,29:3:0:13
#R02R82YG9|DandyPickle|29|13|2|6|0|29:3:0:13,30:3:0:14
#R2GPPJ220|das|30|12|2|6|6|30:3:3:14,29:3:3:13
"""),

("613010027","6/13/26","toman","35v35","""
#QL8CV0P0|gen|1|17|2|4|1|2:1:0:17,6:3:1:15
#QCUCLPPJV|Gr8Conqueror|2|17|2|5|5|2:2:2:17,3:3:3:16
#GQJUGLQRQ|stage6yo|3|16|2|5|3|1:3:3:18,2:2:0:17
#209J8J0RL|Big Steppa|4|15|2|5|5|4:2:2:15,5:3:3:17
#QP0CU0UC8|stage5yo|5|15|2|6|2|10:3:1:14,12:3:1:14
#G0VGRUCC|SwiftyKinja|6|15|2|4|4|6:2:2:15,8:2:2:15
#Y0UUGPRRU|Americanpatriot|7|15|2|6|4|4:3:1:15,7:3:3:15
#9V9QUCLJV|@INSTAGRAM|8|15|2|6|4|8:3:1:15,9:3:3:14
#8J2V8998|DE1|9|15|2|5|5|10:2:2:14,15:3:3:14
#2J9GYQRYC|Jac|10|14|0|0|0|
#GV80Y9L0Y|studkiller|11|14|2|4|4|14:1:1:14,18:3:3:15
#8G8QL98YV|StopImAsianBro|12|14|2|3|2|19:2:1:14,20:1:1:14
#RQCJR8JV|SurgeGold|13|14|2|4|4|13:2:2:14,12:2:2:14
#GRRYCUJP8|crimpo|14|14|2|6|5|14:3:2:14,11:3:3:14
#LGJ9RC9Y9|Halid #1|15|14|2|4|1|20:1:0:14,19:3:1:14
#Q9UJG0RJP|Sumairu|16|14|2|5|5|16:2:2:14,17:3:3:14
#R00L0CY9C|MiniPekka|17|14|2|4|0|16:2:0:14,12:2:0:14
#GRGGPPQ8J|Pam from HR|18|14|0|0|0|
#PGLV2YQC|Kizaru|19|14|2|6|3|20:3:2:14,29:3:1:13
#QLPQC0GQ0|Loading…|20|14|2|6|2|21:3:1:14,30:3:1:13
#2C9JU8LU|Woot|21|14|2|6|6|24:3:3:16,35:3:3:13
#YLGQ20LP8|Brodie|22|14|2|4|4|22:3:3:14,19:1:1:14
#GG89UJ8G0|Kiromiga|23|14|2|5|3|21:2:2:14,27:3:1:13
#GJ20RJ8RP|arius67'|24|13|2|4|3|23:3:3:14,2:1:0:17
#QGRPYC928|⚡️LSWreckless⚡️|25|13|2|4|4|29:2:2:13,30:2:2:13
#QLYP90RPV|Ste|26|13|2|5|5|26:3:3:14,27:2:2:13
#8L9J0R2QJ|SWAGMUFFIN90|27|13|2|2|0|16:1:0:14,6:1:0:15
#YVCJC0VCQ|Marrow|28|13|2|6|6|25:3:3:15,28:3:3:13
#R0GCPRLPL|jj|29|13|2|6|6|32:3:3:13,33:3:3:13
#QUJLUR02G|UNSTOPPABLE ADI|30|13|2|5|5|31:2:2:13,34:3:3:12
#R0RV2P0U0|Pharah|31|13|2|5|0|16:2:0:14,35:3:0:13
#R02R82YG9|DandyPickle|32|13|2|3|0|29:1:0:13,30:2:0:13
#R2GPPJ220|das|33|12|2|5|1|31:3:1:13,30:2:0:13
#QUQ0RUG29|rinz|34|12|0|0|0|
#98VGCVCCC|Tretor|35|12|2|3|0|4:1:0:15,6:2:0:15
"""),

("610230017","6/10/26","war boys","35v35","""
#90QCVGU8U|Slayer|1|18|0|0|0|
#28VU9VCC0|spawnofwar|2|17|1|1|0|3:1:0:17
#QL8CV0P0|gen|3|17|2|6|5|3:3:2:17,2:3:3:18
#GQJUGLQRQ|stage6yo|4|16|2|4|4|3:1:1:17,4:3:3:17
#LC020U2Q|drybonez|5|16|2|5|3|5:2:2:16,9:3:1:15
#209J8J0RL|Big Steppa|6|15|2|5|3|8:3:3:15,9:2:0:15
#QP0CU0UC8|stage5yo|7|15|2|6|6|6:3:3:16,7:3:3:15
#Y0UUGPRRU|Americanpatriot|8|15|2|5|1|1:2:1:18,6:3:0:16
#9V9QUCLJV|@INSTAGRAM|9|15|2|6|4|11:3:3:15,5:3:1:16
#G0VGRUCC|SwiftyKinja|10|15|2|5|5|10:3:3:15,9:2:2:15
#8J2V8998|DE1|11|15|2|4|3|12:3:3:15,1:1:0:18
#LR0CRU9JG|BSGxZion|12|14|0|0|0|
#2J9GYQRYC|Jac|13|14|1|2|2|15:2:2:14
#GV80Y9L0Y|studkiller|14|14|2|5|5|14:2:2:14,22:3:3:15
#GRRYCUJP8|crimpo|15|14|2|6|3|14:3:1:14,13:3:2:15
#LGJ9RC9Y9|Halid #1|16|14|2|6|2|15:3:1:14,16:3:1:14
#RQCJR8JV|SurgeGold|17|14|2|3|2|17:2:1:14,13:1:1:15
#8G8QL98YV|StopImAsianBro|18|14|2|3|3|16:2:2:14,17:1:1:14
#Q9UJG0RJP|Sumairu|19|14|2|6|6|19:3:3:14,18:3:3:14
#R00L0CY9C|MiniPekka|20|14|2|3|3|20:1:1:14,21:2:2:14
#GRGGPPQ8J|Pam from HR|21|14|1|3|1|21:3:1:14
#PGLV2YQC|Kizaru|22|14|2|6|3|20:3:2:14,17:3:1:14
#QLPQC0GQ0|Loading…|23|14|2|3|1|12:2:0:15,1:1:1:18
#G9RY2R9L0|hood|24|14|0|0|0|
#QGRPYC928|⚡️LSWreckless⚡️|25|13|2|6|2|28:3:1:13,29:3:1:13
#QLYP90RPV|Ste|26|13|2|6|6|26:3:3:14,25:3:3:13
#8L9J0R2QJ|SWAGMUFFIN90|27|13|2|2|0|28:1:0:13,29:1:0:13
#PRCQVCCV2|Brandon|28|13|2|4|4|28:2:2:13,29:2:2:13
#R0GCPRLPL|jj|29|13|2|6|6|31:3:3:13,32:3:3:15
#YVCJC0VCQ|Marrow|30|13|2|6|6|30:3:3:13,23:3:3:13
#QLLPQV8VJ|uhlisuh|31|13|1|3|1|35:3:1:13
#QUJLUR02G|UNSTOPPABLE ADI|32|13|2|6|6|24:3:3:13,27:3:3:13
#R02R82YG9|DandyPickle|33|13|2|5|5|33:2:2:13,34:3:3:13
#R2GPPJ220|das|34|12|2|5|3|35:2:2:13,33:3:1:13
#QUQ0RUG29|rinz|35|12|1|1|0|35:1:0:13
"""),

("818082210","6/8/26","Gentlemen","30v30","""
#90QCVGU8U|Slayer|1|18|1|2|2|3:2:2:17
#QL8CV0P0|gen|2|17|1|3|3|2:3:3:17
#QCUCLPPJV|Gr8Conqueror|3|17|1|1|1|1:1:1:18
#GQJUGLQRQ|stage6yo|4|16|1|3|3|4:3:3:17
#L8UC9G0U8|wato|5|16|1|2|2|6:2:2:16
#LC020U2Q|drybonez|6|16|1|2|2|7:2:2:16
#209J8J0RL|Big Steppa|7|15|1|3|3|8:3:3:15
#Y0UUGPRRU|Americanpatriot|9|15|1|3|3|9:3:3:15
#G0VGRUCC|SwiftyKinja|10|15|1|3|3|10:3:3:15
#8J2V8998|DE1|11|15|1|3|3|11:3:3:15
#2J9GYQRYC|Jac|12|14|1|2|2|12:2:2:14
#GV80Y9L0Y|studkiller|17|14|1|3|3|13:3:3:15
#LGJ9RC9Y9|Halid #1|18|14|1|2|2|14:2:2:14
#RQCJR8JV|SurgeGold|19|14|1|1|1|15:1:1:14
#GRRYCUJP8|crimpo|20|14|1|3|3|16:3:3:14
#Q9UJG0RJP|Sumairu|21|14|1|2|2|18:2:2:14
#R00L0CY9C|MiniPekka|22|14|1|3|3|19:3:3:14
#GJLRURGC2|Cole|23|14|1|3|3|21:3:3:16
#GRGGPPQ8J|Pam from HR|24|14|1|3|3|22:3:3:14
#PGLV2YQC|Kizaru|25|14|1|3|3|23:3:3:14
#QLPQC0GQ0|Loading…|26|14|1|3|3|24:3:3:14
#GJ20RJ8RP|arius67'|28|13|1|3|3|26:3:3:14
#QYQU2JYYC|MR. ASURAN YT|33|13|1|3|3|27:3:3:13
#QUJLUR02G|UNSTOPPABLE ADI|37|13|0|0|0|
#R0RV2P0U0|Pharah|38|13|1|3|3|31:3:3:12
#R02R82YG9|DandyPickle|39|13|1|3|3|34:3:3:11
#R22Q89CCU|Stevie Wonder|41|12|1|3|3|35:3:3:11
#R2GPPJ220|das|42|12|1|3|3|36:3:3:11
#QUQ0RUG29|rinz|43|12|1|3|3|37:3:3:10
#98VGCVCCC|Tretor|44|11|1|3|3|39:3:3:10
""", False, True),

("718011854","6/7/26","фиксики","30v30","""
#90QCVGU8U|Slayer|1|18|1|3|3|3:3:3:16
#QL8CV0P0|gen|2|17|1|3|3|2:3:3:17
#QCUCLPPJV|Gr8Conqueror|3|17|1|3|3|1:3:3:17
#GQJUGLQRQ|stage6yo|4|16|1|3|3|4:3:3:16
#L8UC9G0U8|wato|5|16|1|2|2|5:2:2:16
#LC020U2Q|drybonez|6|16|1|3|3|6:3:3:16
#209J8J0RL|Big Steppa|7|15|1|3|3|7:3:3:14
#Y0UUGPRRU|Americanpatriot|9|15|1|3|3|9:3:3:14
#G0VGRUCC|SwiftyKinja|10|15|1|1|1|10:1:1:14
#8J2V8998|DE1|11|15|1|3|3|11:3:3:14
#LGJ9RC9Y9|Halid #1|20|14|1|3|3|13:3:3:13
#GRRYCUJP8|crimpo|21|14|1|3|3|14:3:3:13
#R00L0CY9C|MiniPekka|22|14|1|3|3|15:3:3:13
#GJLRURGC2|Cole|23|14|1|3|3|16:3:3:13
#GRGGPPQ8J|Pam from HR|24|14|1|3|3|19:3:3:13
#PGLV2YQC|Kizaru|25|14|1|3|3|21:3:3:13
#QLPQC0GQ0|Loading…|26|14|1|3|3|22:3:3:13
#GJ20RJ8RP|arius67'|28|13|1|3|3|24:3:3:13
#8L9J0R2QJ|SWAGMUFFIN90|30|13|1|3|3|26:3:3:13
#QLYP90RPV|Ste|32|13|1|3|3|27:3:3:13
#QYQU2JYYC|MR. ASURAN YT|33|13|0|0|0|
#YVCJC0VCQ|Marrow|34|13|1|3|3|29:3:3:13
#R0GCPRLPL|jj|35|13|1|2|2|33:2:2:13
#QUJLUR02G|UNSTOPPABLE ADI|37|13|1|3|3|31:3:3:13
#R0RV2P0U0|Pharah|38|13|1|3|3|30:3:3:13
#R02R82YG9|DandyPickle|39|13|1|3|3|34:3:3:12
#PQ98J82PR|F16|40|13|1|3|3|35:3:3:12
#R22Q89CCU|Stevie Wonder|41|12|1|3|3|36:3:3:12
#R2GPPJ220|das|42|12|1|3|3|39:3:3:12
#QUQ0RUG29|rinz|43|12|1|1|1|40:1:1:12
""", False, True),

("617554103","6/6/26","Family Clan","30v30","""
#90QCVGU8U|Slayer|1|18|1|3|3|3:3:3:16
#QL8CV0P0|gen|2|17|1|3|3|2:3:3:16
#QCUCLPPJV|Gr8Conqueror|3|17|1|3|3|1:3:3:17
#GQJUGLQRQ|stage6yo|4|16|1|3|3|4:3:3:15
#L8UC9G0U8|wato|5|16|1|2|2|5:2:2:15
#LC020U2Q|drybonez|6|16|1|3|3|6:3:3:15
#209J8J0RL|Big Steppa|7|15|1|3|3|7:3:3:15
#QP0CU0UC8|stage5yo|8|15|1|3|3|8:3:3:15
#Y0UUGPRRU|Americanpatriot|9|15|1|3|3|9:3:3:15
#G0VGRUCC|SwiftyKinja|10|15|1|3|3|10:3:3:15
#8J2V8998|DE1|11|15|1|3|3|11:3:3:15
#2J9GYQRYC|Jac|12|14|1|2|2|12:2:2:15
#RQCJR8JV|SurgeGold|17|14|1|3|3|13:3:3:15
#GV80Y9L0Y|studkiller|18|14|1|3|3|14:3:3:15
#Q9UJG0RJP|Sumairu|19|14|1|2|2|15:2:2:15
#LGJ9RC9Y9|Halid #1|20|14|1|2|2|16:2:2:15
#GRRYCUJP8|crimpo|21|14|1|3|3|17:3:3:15
#R00L0CY9C|MiniPekka|22|14|1|3|3|18:3:3:15
#GJLRURGC2|Cole|23|14|1|2|2|19:2:2:15
#GRGGPPQ8J|Pam from HR|24|14|1|1|1|20:1:1:15
#PGLV2YQC|Kizaru|25|14|1|3|3|21:3:3:15
#QLPQC0GQ0|Loading…|26|14|1|3|3|22:3:3:15
#GJ20RJ8RP|arius67'|28|13|1|3|3|23:3:3:15
#PRCQVCCV2|Brandon|29|13|1|1|1|24:1:1:15
#8L9J0R2QJ|SWAGMUFFIN90|30|13|1|2|2|25:2:2:15
#R0GCPRLPL|jj|35|13|1|3|3|29:3:3:15
#QUJLUR02G|UNSTOPPABLE ADI|37|13|1|3|3|27:3:3:15
#R0RV2P0U0|Pharah|38|13|1|3|3|28:3:3:15
#R02R82YG9|DandyPickle|39|13|0|0|0|
#PQ98J82PR|F16|40|13|1|3|3|30:3:3:12
""", False, True),

("517551714","6/5/26","SPARTA","30v30","""
#90QCVGU8U|Slayer|1|18|1|2|2|1:2:2:17
#QL8CV0P0|gen|2|17|1|3|3|2:3:3:17
#QCUCLPPJV|Gr8Conqueror|3|17|1|3|3|3:3:3:17
#GQJUGLQRQ|stage6yo|4|16|1|3|3|4:3:3:16
#L8UC9G0U8|wato|5|16|1|1|1|5:1:1:16
#LC020U2Q|drybonez|6|16|1|3|3|6:3:3:15
#209J8J0RL|Big Steppa|7|15|1|3|3|7:3:3:15
#Y0UUGPRRU|Americanpatriot|8|15|1|3|3|8:3:3:15
#QP0CU0UC8|stage5yo|9|15|1|3|3|9:3:3:15
#G0VGRUCC|SwiftyKinja|10|15|1|3|3|11:3:3:15
#8J2V8998|DE1|11|15|1|3|3|12:3:3:15
#2J9GYQRYC|Jac|12|14|1|2|2|13:2:2:14
#GV80Y9L0Y|studkiller|17|14|1|1|1|15:1:1:14
#RQCJR8JV|SurgeGold|18|14|1|3|3|16:3:3:14
#Q9UJG0RJP|Sumairu|19|14|1|3|3|19:3:3:14
#LGJ9RC9Y9|Halid #1|20|14|1|3|3|20:3:3:14
#GRRYCUJP8|crimpo|21|14|1|3|3|22:3:3:14
#R00L0CY9C|MiniPekka|22|14|1|3|3|23:3:3:14
#GJLRURGC2|Cole|23|14|1|3|3|24:3:3:14
#GRGGPPQ8J|Pam from HR|24|14|1|2|2|25:2:2:14
#PGLV2YQC|Kizaru|25|14|1|3|3|26:3:3:14
#QLPQC0GQ0|Loading…|26|14|1|2|2|27:2:2:14
#GJ20RJ8RP|arius67'|28|13|1|3|3|29:3:3:14
#PRCQVCCV2|Brandon|29|13|1|2|2|30:2:2:14
#8L9J0R2QJ|SWAGMUFFIN90|30|13|1|2|2|33:2:2:15
#QLYP90RPV|Ste|31|13|1|3|3|34:3:3:14
#QGRPYC928|⚡️LSWreckless⚡️|32|13|1|3|3|35:3:3:14
#QYQU2JYYC|MR. ASURAN YT|33|13|1|1|1|36:1:1:13
#YVCJC0VCQ|Marrow|34|13|1|3|3|40:3:3:12
#QLLPQV8VJ|uhlisuh|35|13|1|3|3|41:3:3:11
""", False, True),

("417523054","6/4/26","SS RAIDERS","30v30","""
#90QCVGU8U|Slayer|1|18|1|2|2|1:2:2:17
#QL8CV0P0|gen|2|17|1|3|3|2:3:3:16
#QCUCLPPJV|Gr8Conqueror|3|17|1|3|3|3:3:3:15
#GQJUGLQRQ|stage6yo|4|16|1|3|3|4:3:3:15
#LC020U2Q|drybonez|6|16|1|3|3|5:3:3:15
#209J8J0RL|Big Steppa|7|15|1|3|3|7:3:3:14
#Y0UUGPRRU|Americanpatriot|9|15|1|3|3|8:3:3:14
#G0VGRUCC|SwiftyKinja|10|15|1|3|3|9:3:3:14
#8J2V8998|DE1|11|15|1|3|3|10:3:3:14
#2J9GYQRYC|Jac|12|14|1|3|3|11:3:3:14
#GV80Y9L0Y|studkiller|17|14|1|3|3|12:3:3:14
#RQCJR8JV|SurgeGold|18|14|1|3|3|13:3:3:13
#Q9UJG0RJP|Sumairu|19|14|1|3|3|14:3:3:13
#GRRYCUJP8|crimpo|20|14|1|3|3|15:3:3:15
#R00L0CY9C|MiniPekka|21|14|1|3|3|16:3:3:13
#LGJ9RC9Y9|Halid #1|22|14|1|3|3|17:3:3:13
#GJLRURGC2|Cole|23|14|1|3|3|18:3:3:12
#GRGGPPQ8J|Pam from HR|24|14|1|3|3|19:3:3:12
#PGLV2YQC|Kizaru|25|14|1|3|3|20:3:3:12
#PRCQVCCV2|Brandon|29|13|1|3|3|25:3:3:11
#QGRPYC928|⚡️LSWreckless⚡️|30|13|1|3|3|22:3:3:13
#QYQU2JYYC|MR. ASURAN YT|32|13|1|3|3|23:3:3:12
#YVCJC0VCQ|Marrow|34|13|1|3|3|24:3:3:13
#R0GCPRLPL|jj|36|13|1|3|3|21:3:3:12
#QUJLUR02G|UNSTOPPABLE ADI|37|13|1|3|3|28:3:3:10
#R0RV2P0U0|Pharah|38|13|1|3|3|30:3:3:9
#R02R82YG9|DandyPickle|39|13|1|3|3|31:3:3:9
#PQ98J82PR|F16|40|13|1|3|3|33:3:3:9
#R22Q89CCU|Stevie Wonder|41|12|1|3|3|34:3:3:9
#QUQ0RUG29|rinz|43|12|1|3|3|37:3:3:9
""", False, True),

("317373071","6/3/26","The Microwave","30v30","""
#90QCVGU8U|Slayer|1|18|1|2|2|1:2:2:16
#QL8CV0P0|gen|2|17|1|3|3|2:3:3:16
#QCUCLPPJV|Gr8Conqueror|3|17|1|3|3|3:3:3:16
#GQJUGLQRQ|stage6yo|4|16|1|3|3|4:3:3:16
#L8UC9G0U8|wato|5|16|1|2|2|5:2:2:16
#LC020U2Q|drybonez|6|16|1|2|2|6:2:2:16
#209J8J0RL|Big Steppa|7|15|1|3|3|7:3:3:16
#Y0UUGPRRU|Americanpatriot|8|15|1|2|2|10:2:2:16
#QP0CU0UC8|stage5yo|9|15|1|2|2|11:2:2:16
#G0VGRUCC|SwiftyKinja|10|15|1|2|2|12:2:2:16
#8J2V8998|DE1|11|15|1|2|2|13:2:2:16
#2J9GYQRYC|Jac|12|14|1|2|2|14:2:2:16
#8YJCVQL9L|rour|15|14|1|1|1|15:1:1:16
#GV80Y9L0Y|studkiller|17|14|1|2|2|16:2:2:15
#Q9UJG0RJP|Sumairu|18|14|1|2|2|20:2:2:15
#RQCJR8JV|SurgeGold|19|14|1|1|1|21:1:1:15
#GRRYCUJP8|crimpo|20|14|1|3|3|22:3:3:15
#R00L0CY9C|MiniPekka|21|14|1|3|3|23:3:3:15
#GRGGPPQ8J|Pam from HR|22|14|1|1|1|24:1:1:15
#GJLRURGC2|Cole|23|14|1|1|1|25:1:1:16
#PGLV2YQC|Kizaru|24|14|1|2|2|26:2:2:15
#LGJ9RC9Y9|Halid #1|25|14|1|1|1|27:1:1:15
#QLPQC0GQ0|Loading…|26|14|1|2|2|28:2:2:15
#GJ20RJ8RP|arius67'|28|13|1|3|3|29:3:3:15
#PRCQVCCV2|Brandon|29|13|1|1|1|32:1:1:14
#QGRPYC928|⚡️LSWreckless⚡️|31|13|1|2|2|33:2:2:14
#8L9J0R2QJ|SWAGMUFFIN90|32|13|1|1|1|35:1:1:14
#QLYP90RPV|Ste|33|13|1|2|2|38:2:2:14
#YVCJC0VCQ|Marrow|34|13|1|3|3|42:3:3:15
#QLLPQV8VJ|uhlisuh|35|13|1|2|2|43:2:2:13
""", False, True),

("217372345","6/2/26","Bama Boyz","30v30","""
#90QCVGU8U|Slayer|1|18|1|2|2|1:2:2:18
#QL8CV0P0|gen|2|17|1|3|3|2:3:3:18
#QCUCLPPJV|Gr8Conqueror|3|17|1|2|2|3:2:2:18
#GQJUGLQRQ|stage6yo|4|16|1|3|3|4:3:3:18
#L8UC9G0U8|wato|5|16|0|0|0|
#LC020U2Q|drybonez|6|16|1|1|1|6:1:1:17
#209J8J0RL|Big Steppa|7|15|1|1|1|7:1:1:17
#Y0UUGPRRU|Americanpatriot|8|15|1|2|2|8:2:2:17
#QP0CU0UC8|stage5yo|9|15|1|3|3|9:3:3:17
#G0VGRUCC|SwiftyKinja|10|15|1|2|2|11:2:2:16
#8J2V8998|DE1|11|15|1|1|1|12:1:1:16
#2J9GYQRYC|Jac|12|14|1|1|1|13:1:1:16
#8YJCVQL9L|rour|15|14|1|2|2|14:2:2:16
#Q9UJG0RJP|Sumairu|17|14|1|1|1|15:1:1:16
#RQCJR8JV|SurgeGold|18|14|1|2|2|16:2:2:16
#GV80Y9L0Y|studkiller|19|14|1|2|2|18:2:2:16
#GRRYCUJP8|crimpo|20|14|1|2|2|19:2:2:16
#R00L0CY9C|MiniPekka|21|14|1|2|2|20:2:2:17
#GJLRURGC2|Cole|22|14|1|2|2|21:2:2:16
#GRGGPPQ8J|Pam from HR|23|14|1|1|1|22:1:1:15
#PGLV2YQC|Kizaru|24|14|1|3|3|24:3:3:16
#LGJ9RC9Y9|Halid #1|25|14|1|3|3|25:3:3:16
#QLPQC0GQ0|Loading…|26|14|1|3|3|26:3:3:17
#PRCQVCCV2|Brandon|28|13|1|2|2|27:2:2:16
#GJ20RJ8RP|arius67'|29|13|1|3|3|28:3:3:16
#QGRPYC928|⚡️LSWreckless⚡️|31|13|1|2|2|30:2:2:16
#QLYP90RPV|Ste|32|13|1|3|3|31:3:3:14
#8L9J0R2QJ|SWAGMUFFIN90|33|13|1|3|3|32:3:3:16
#YVCJC0VCQ|Marrow|34|13|1|1|1|35:1:1:13
#QLLPQV8VJ|uhlisuh|35|13|1|3|3|36:3:3:11
""", False, True),


("273131437","5/31/26","Friendj of wer","30v30","""
#90QCVGU8U|Slayer|1|18|2|6|0|1:3:0:18,2:3:0:17
#QCUCLPPJV|Gr8Conqueror|2|17|2|5|5|1:3:3:18,4:2:2:16
#GQJUGLQRQ|stage6yo|3|16|2|6|6|3:3:3:17,2:3:3:17
#L8UC9G0U8|wato|4|16|1|3|1|19:3:1:14
#209J8J0RL|Big Steppa|5|15|2|6|2|5:3:1:16,4:3:1:16
#Y0UUGPRRU|Americanpatriot|6|15|0|0|0|
#QP0CU0UC8|stage5yo|7|15|2|6|6|7:3:3:15,6:3:3:15
#8J2V8998|DE1|8|15|2|5|3|10:3:3:14,2:2:0:17
#G0VGRUCC|SwiftyKinja|9|14|2|6|6|9:3:3:14,8:3:3:16
#2J9GYQRYC|Jac|10|14|2|6|0|9:3:0:14,20:3:0:13
#GRRYCUJP8|crimpo|11|14|2|5|3|11:3:1:14,5:2:2:16
#GV80Y9L0Y|studkiller|12|14|2|6|6|12:3:3:14,16:3:3:14
#R00L0CY9C|MiniPekka|13|14|2|5|5|13:3:3:14,11:2:2:14
#GJLRURGC2|Cole|14|14|2|6|4|18:3:3:14,17:3:1:14
#PGLV2YQC|Kizaru|15|14|2|6|6|20:3:3:13,15:3:3:14
#GRGGPPQ8J|Pam from HR|16|14|1|2|0|16:2:0:14
#LGJ9RC9Y9|Halid #1|17|14|1|2|2|17:2:2:14
#QLPQC0GQ0|Loading…|18|14|2|4|0|19:2:0:14,9:2:0:14
#GJ20RJ8RP|arius67'|19|13|2|5|5|14:3:3:14,19:2:2:14
#QYQU2JYYC|MR. ASURAN YT|20|13|2|4|0|1:2:0:18,2:2:0:17
#QLYP90RPV|Ste|21|13|2|6|6|23:3:3:13,22:3:3:13
#8L9J0R2QJ|SWAGMUFFIN90|22|13|0|0|0|
#QLLPQV8VJ|uhlisuh|23|13|2|6|0|26:3:0:13,27:3:0:13
#YVCJC0VCQ|Marrow|24|13|2|6|6|21:3:3:13,26:3:3:13
#R0GCPRLPL|jj|25|13|2|6|6|25:3:3:13,24:3:3:13
#QUJLUR02G|UNSTOPPABLE ADI|26|13|2|6|0|25:3:0:13,27:3:0:13
#R22Q89CCU|Stevie Wonder|27|12|2|3|0|5:1:0:16,9:2:0:14
#R2GPPJ220|das|28|12|2|6|6|28:3:3:13,27:3:3:13
#QUQ0RUG29|rinz|29|12|2|6|6|29:3:3:12,30:3:3:9
#98VGCVCCC|Tretor|30|11|0|0|0|
""", False, False),


("272906647","5/29/26","⚡INDIAN KINGDOM","30v30","""
#90QCVGU8U|Slayer|1|18|2|6|6|3:3:3:16,4:3:3:17
#QCUCLPPJV|Gr8Conqueror|2|17|2|6|6|2:3:3:16,1:3:3:17
#GQJUGLQRQ|stage6yo|3|16|2|6|0|1:3:0:17,2:3:0:16
#L8UC9G0U8|wato|4|16|1|3|1|22:3:1:14
#209J8J0RL|Big Steppa|5|15|2|6|6|6:3:3:15,5:3:3:15
#Y0UUGPRRU|Americanpatriot|6|15|2|6|2|12:3:1:14,14:3:1:14
#QP0CU0UC8|stage5yo|7|15|2|6|2|9:3:1:15,20:3:1:15
#8J2V8998|DE1|8|15|2|6|6|7:3:3:15,8:3:3:16
#G0VGRUCC|SwiftyKinja|9|14|2|5|5|9:2:2:15,10:3:3:16
#2J9GYQRYC|Jac|10|14|2|4|0|15:2:0:14,14:2:0:14
#GRRYCUJP8|crimpo|11|14|2|6|6|11:3:3:15,15:3:3:14
#R00L0CY9C|MiniPekka|12|14|2|4|4|12:2:2:14,14:2:2:14
#GV80Y9L0Y|studkiller|13|14|2|6|6|13:3:3:14,18:3:3:15
#GJLRURGC2|Cole|14|14|2|3|0|22:1:0:14,14:2:0:14
#PYLY8RVY9|Mr.Minzy kipz|15|14|0|0|0|
#PGLV2YQC|Kizaru|16|14|2|6|6|16:3:3:14,21:3:3:14
#GRGGPPQ8J|Pam from HR|17|14|1|3|3|19:3:3:14
#LGJ9RC9Y9|Halid #1|18|14|2|5|3|17:3:3:14,22:2:0:14
#GJ0C8090C|atlas|19|14|0|0|0|
#QLPQC0GQ0|Loading…|20|14|0|0|0|
#QLYP90RPV|Ste|21|13|2|5|3|25:3:3:13,22:2:0:14
#8L9J0R2QJ|SWAGMUFFIN90|22|13|2|2|0|1:1:0:17,2:1:0:16
#QLLPQV8VJ|uhlisuh|23|13|1|3|3|23:3:3:16
#YVCJC0VCQ|Marrow|24|13|2|5|5|24:3:3:13,22:2:2:14
#R0GCPRLPL|jj|25|13|2|5|5|20:2:2:15,30:3:3:12
#QUJLUR02G|UNSTOPPABLE ADI|26|13|1|2|0|22:2:0:14
#PQ98J82PR|F16|27|13|1|3|3|26:3:3:13
#R22Q89CCU|Stevie Wonder|28|12|2|5|5|28:2:2:13,27:3:3:12
#R2GPPJ220|das|29|12|2|6|4|29:3:3:12,28:3:1:13
#QUQ0RUG29|rinz|30|12|0|0|0|
""", False, False),


("272696863","5/27/26","SARYAGAW","35v35","""
#9RQURV0UQ|•KAILAN•|1|18|2|6|6|1:3:3:18,2:3:3:18
#9VPQ9YPCV|Onestatefan|2|18|0|0|0|
#90QCVGU8U|Slayer|3|18|2|4|0|3:2:0:17,2:2:0:18
#QL8CV0P0|gen|4|17|2|6|6|10:3:3:15,8:3:3:17
#QCUCLPPJV|Gr8Conqueror|5|17|2|5|5|5:3:3:17,3:2:2:17
#GQJUGLQRQ|stage6yo|6|16|2|6|5|6:3:3:17,4:3:2:17
#209J8J0RL|Big Steppa|7|15|2|6|2|12:3:1:15,16:3:1:14
#Y0UUGPRRU|Americanpatriot|8|15|2|6|6|7:3:3:18,11:3:3:15
#QP0CU0UC8|stage5yo|9|15|2|6|6|9:3:3:15,13:3:3:15
#8J2V8998|DE1|10|15|2|4|2|12:2:2:15,3:2:0:17
#G0VGRUCC|SwiftyKinja|11|14|2|4|0|16:2:0:14,12:2:0:15
#2J9GYQRYC|Jac|12|14|2|4|0|22:2:0:13,16:2:0:14
#L0Y208C22|OOLIJ|13|14|0|0|0|
#GRRYCUJP8|crimpo|14|14|2|6|0|11:3:0:15,9:3:0:15
#R2C2RJRY|Aldich|15|14|0|0|0|
#RQCJR8JV|SurgeGold|16|14|2|4|0|16:1:0:14,17:3:0:14
#GJLRURGC2|Cole|17|14|2|6|3|32:3:0:16,14:3:3:15
#GRGGPPQ8J|Pam from HR|18|14|2|4|3|18:3:3:13,16:1:0:14
#PGLV2YQC|Kizaru|19|14|2|5|3|19:3:3:13,16:2:0:14
#GV80Y9L0Y|studkiller|20|14|2|6|6|20:3:3:13,17:3:3:14
#QLPQC0GQ0|Loading…|21|14|2|6|6|21:3:3:13,25:3:3:13
#R00L0CY9C|MiniPekka|22|14|2|5|5|22:3:3:13,16:2:2:14
#GJ20RJ8RP|arius67'|23|13|2|3|1|16:2:0:14,4:1:1:17
#PRCQVCCV2|Brandon|24|13|2|5|3|24:3:3:13,16:2:0:14
#QYQU2JYYC|MR. ASURAN YT|25|13|0|0|0|
#QLYP90RPV|Ste|26|13|2|5|3|26:3:3:13,16:2:0:14
#8L9J0R2QJ|SWAGMUFFIN90|27|13|2|2|0|1:1:0:18,4:1:0:17
#QGRPYC928|⚡️LSWreckless⚡️|28|13|1|3|3|28:3:3:13
#QLLPQV8VJ|uhlisuh|29|13|1|3|3|29:3:3:13
#YVCJC0VCQ|Marrow|30|13|2|5|3|16:2:0:14,23:3:3:13
#QUJLUR02G|UNSTOPPABLE ADI|31|13|1|3|3|31:3:3:12
#R0GCPRLPL|jj|32|13|2|6|6|30:3:3:13,27:3:3:13
#QV09QUV8G|1234567890|33|14|0|0|0|
#R22Q89CCU|Stevie Wonder|34|12|2|6|6|34:3:3:12,33:3:3:12
#R2GPPJ220|das|35|12|2|6|6|35:3:3:11,32:3:3:12
""", False, False),


("272454773","5/25/26","UNITY ID","35v35","""
#9VPQ9YPCV|Onestatefan|1|18|2|6|6|6:3:3:15,24:3:3:13
#90QCVGU8U|Slayer|2|18|2|5|5|7:3:3:15,1:2:2:18
#QL8CV0P0|gen|3|17|2|6|6|3:3:3:16,2:3:3:17
#GQJUGLQRQ|stage6yo|4|16|2|6|6|4:3:3:16,5:3:3:16
#209J8J0RL|Big Steppa|5|15|2|6|6|8:3:3:15,9:3:3:14
#Y0UUGPRRU|Americanpatriot|6|15|2|4|0|1:2:0:18,2:2:0:17
#QP0CU0UC8|stage5yo|7|15|2|6|0|6:3:0:15,5:3:0:16
#8J2V8998|DE1|8|15|2|4|0|3:2:0:16,4:2:0:16
#2J9GYQRYC|Jac|9|14|2|6|5|28:3:2:12,35:3:3:10
#L0Y208C22|OOLIJ|10|14|0|0|0|
#GRRYCUJP8|crimpo|11|14|2|6|6|10:3:3:14,11:3:3:14
#GRGGPPQ8J|Pam from HR|12|14|2|6|6|29:3:3:12,34:3:3:11
#GJLRURGC2|Cole|13|14|2|6|6|13:3:3:14,12:3:3:14
#PGLV2YQC|Kizaru|14|14|2|6|2|19:3:1:13,32:3:1:11
#GV80Y9L0Y|studkiller|15|14|2|6|6|15:3:3:13,14:3:3:14
#QLPQC0GQ0|Loading…|16|14|2|4|4|16:1:1:13,20:3:3:13
#LRRP0J28U|``FNC legend``|17|13|0|0|0|
#GJ0C8090C|atlas|18|13|2|6|2|22:3:1:13,23:3:1:13
#R00L0CY9C|MiniPekka|19|13|2|6|6|18:3:3:13,17:3:3:13
#888PUC990|kargho king|20|13|2|4|2|22:2:2:13,23:2:0:13
#GJ20RJ8RP|arius67'|21|13|2|6|5|21:3:3:13,16:3:2:13
#QYQU2JYYC|MR. ASURAN YT|22|13|2|2|0|3:1:0:16,4:1:0:16
#PRCQVCCV2|Brandon|23|13|2|3|3|23:2:2:13,28:1:1:12
#QLYP90RPV|Ste|24|13|2|6|0|30:3:0:13,24:3:0:13
#8L9J0R2QJ|SWAGMUFFIN90|25|13|2|3|0|1:1:0:18,2:2:0:17
#G82YL29Y0|gholey|26|13|0|0|0|
#YVCJC0VCQ|Marrow|27|13|2|5|5|27:3:3:12,19:2:2:13
#QUJLUR02G|UNSTOPPABLE ADI|28|13|0|0|0|
#R0GCPRLPL|jj|29|13|2|6|6|25:3:3:13,26:3:3:12
#QQLJ8GGRJ|ag 2|30|13|2|6|0|31:3:0:12,26:3:0:12
#R22Q89CCU|Stevie Wonder|31|12|0|0|0|
#R2GPPJ220|das|32|12|2|6|6|31:3:3:12,30:3:3:13
#QUQ0RUG29|rinz|33|12|2|5|5|33:3:3:11,32:2:2:11
#98VGCVCCC|Tretor|34|11|2|2|0|1:2:0:18,2:0:0:17
#QJL9ULYY0|high|35|11|0|0|0|
""", False, False),


("272138237","5/23/26","INVADERS","35v35","""
#9VPQ9YPCV|Onestatefan|1|18|2|6|6|4:3:3:15,1:3:3:18
#QL8CV0P0|gen|2|17|2|6|6|2:3:3:17,5:3:3:15
#GQJUGLQRQ|stage6yo|3|16|2|6|4|3:3:3:15,27:3:1:13
#209J8J0RL|Big Steppa|4|15|2|6|6|8:3:3:14,12:3:3:14
#Y0UUGPRRU|Americanpatriot|5|15|2|6|4|13:3:1:14,17:3:3:14
#QP0CU0UC8|stage5yo|6|15|1|3|3|6:3:3:15
#8J2V8998|DE1|7|15|2|4|3|7:3:3:14,3:1:0:15
#2J9GYQRYC|Jac|8|14|1|2|0|29:2:0:13
#GRRYCUJP8|crimpo|9|14|2|5|4|9:3:3:14,13:2:1:14
#GRGGPPQ8J|Pam from HR|10|14|2|6|6|10:3:3:14,19:3:3:13
#GV80Y9L0Y|studkiller|11|14|2|6|6|11:3:3:14,14:3:3:14
#GJLRURGC2|Cole|12|14|2|5|4|20:2:2:13,25:3:2:13
#PGLV2YQC|Kizaru|13|14|2|4|2|13:1:1:14,23:3:1:13
#LRRP0J28U|``FNC legend``|14|13|0|0|0|
#GJ0C8090C|atlas|15|13|2|6|6|15:3:3:14,16:3:3:14
#QLPQC0GQ0|Loading…|16|13|1|2|0|15:2:0:14
#R00L0CY9C|MiniPekka|17|13|2|6|2|20:3:1:13,22:3:1:13
#GJ20RJ8RP|arius67'|18|13|2|5|3|18:3:3:14,20:2:0:13
#888PUC990|kargho king|19|13|2|6|4|35:3:2:12,34:3:2:13
#QYQU2JYYC|MR. ASURAN YT|20|13|0|0|0|
#QLYP90RPV|Ste|21|13|2|5|5|21:3:3:13,27:2:2:13
#PRCQVCCV2|Brandon|22|13|2|4|2|22:2:2:13,25:2:0:13
#8L9J0R2QJ|SWAGMUFFIN90|23|13|2|4|1|29:3:1:13,1:1:0:18
#G82YL29Y0|gholey|24|13|2|4|2|29:2:2:13,22:2:0:13
#QLLPQV8VJ|uhlisuh|25|13|2|3|1|25:1:1:13,32:2:0:13
#YVCJC0VCQ|Marrow|26|13|2|6|6|26:3:3:13,24:3:3:13
#QUJLUR02G|UNSTOPPABLE ADI|27|13|2|5|5|28:3:3:13,23:2:2:13
#R0GCPRLPL|jj|28|13|2|5|5|33:3:3:13,32:2:2:13
#QQLJ8GGRJ|ag 2|29|13|2|4|2|30:3:2:14,29:1:0:13
#GJ9V90QRY|Lalit|30|13|0|0|0|
#R22Q89CCU|Stevie Wonder|31|12|2|6|4|31:3:3:13,32:3:1:13
#R2GPPJ220|das|32|12|2|2|1|35:1:1:12,24:1:0:13
#QUQ0RUG29|rinz|33|12|1|1|1|30:1:1:14
#98VGCVCCC|Tretor|34|11|2|3|0|29:2:0:13,4:1:0:15
#QJL9ULYY0|high|35|11|1|1|1|34:1:1:13
""", False, False),


("271917758","5/21/26","Tyran","40v40","""
#9VPQ9YPCV|Onestatefan|1|18|2|6|6|5:3:3:14,1:3:3:16
#QL8CV0P0|gen|2|17|2|6|6|3:3:3:15,4:3:3:15
#GQJUGLQRQ|stage6yo|3|16|2|6|4|2:3:3:16,6:3:1:14
#209J8J0RL|Big Steppa|4|15|2|5|5|6:2:2:14,7:3:3:14
#Y0UUGPRRU|Americanpatriot|5|15|2|6|2|22:3:1:13,23:3:1:13
#2J9GYQRYC|Jac|6|14|2|4|1|25:3:1:13,7:1:0:14
#GRRYCUJP8|crimpo|7|14|2|6|2|12:3:1:14,21:3:1:13
#QP0CU0UC8|stage5yo|8|15|2|6|6|9:3:3:14,8:3:3:14
#8J2V8998|DE1|9|15|2|6|4|14:3:3:14,10:3:1:14
#GRGGPPQ8J|Pam from HR|10|14|1|2|2|10:2:2:14
#GV80Y9L0Y|studkiller|11|14|2|6|6|11:3:3:14,13:3:3:14
#RQCJR8JV|SurgeGold|12|14|2|2|2|12:2:2:14,2:0:0:16
#GJLRURGC2|Cole|13|14|2|5|3|16:3:3:13,25:2:0:13
#LRRP0J28U|``FNC legend``|14|13|2|4|4|22:2:2:13,23:2:2:13
#QLPQC0GQ0|Loading…|15|13|2|4|0|15:2:0:13,14:2:0:14
#GJ0C8090C|atlas|16|13|2|6|4|19:3:1:13,18:3:3:13
#GYYR2VLR2|Danish|17|13|0|0|0|
#P9JPJ80CG|Aye|18|13|2|4|0|18:1:0:13,15:3:0:13
#PGLV2YQC|Kizaru|19|13|2|5|3|19:2:2:13,29:3:1:13
#R00L0CY9C|MiniPekka|20|13|2|6|6|20:3:3:13,17:3:3:13
#QPQV02G98|ReuDan.TT|21|13|2|5|4|21:2:2:13,32:3:2:13
#QYQU2JYYC|MR. ASURAN YT|22|13|2|6|2|28:3:1:13,30:3:1:13
#888PUC990|kargho king|23|13|2|5|0|40:2:0:12,39:3:0:13
#GJ20RJ8RP|arius67'|24|13|2|5|3|25:2:2:13,27:3:1:13
#QLYP90RPV|Ste|25|13|2|6|6|36:3:3:13,34:3:3:13
#PRCQVCCV2|Brandon|26|13|2|4|4|27:2:2:13,28:2:2:13
#QJQVQ0GGR|lokmane|27|13|0|0|0|
#8L9J0R2QJ|SWAGMUFFIN90|28|13|2|4|1|35:3:1:13,8:1:0:14
#G82YL29Y0|gholey|29|13|2|5|5|26:3:3:13,35:2:2:13
#QLLPQV8VJ|uhlisuh|30|13|2|5|3|30:2:2:13,39:3:1:13
#YVCJC0VCQ|Marrow|31|13|2|6|6|31:3:3:13,15:3:3:13
#QUJLUR02G|UNSTOPPABLE ADI|32|13|2|5|5|33:3:3:13,29:2:2:13
#R0GCPRLPL|jj|33|13|2|4|4|32:1:1:13,37:3:3:13
#QQLJ8GGRJ|ag 2|34|13|2|6|4|24:3:3:13,40:3:1:12
#GJ9V90QRY|Lalit|35|13|0|0|0|
#R22Q89CCU|Stevie Wonder|36|12|1|2|0|40:2:0:12
#R2GPPJ220|das|37|12|2|5|5|39:2:2:13,38:3:3:13
#QUQ0RUG29|rinz|38|12|0|0|0|
#98VGCVCCC|Tretor|39|11|2|2|0|8:1:0:14,12:1:0:14
#QJL9ULYY0|high|40|11|2|3|2|40:2:2:12,39:1:0:13
""", False, False),


("271683120","5/19/26","Aikatsu likes","30v30","""
#9VPQ9YPCV|Onestatefan|1|18|2|6|6|2:3:3:18,1:3:3:17
#GQJUGLQRQ|stage6yo|2|16|2|6|6|3:3:3:17,4:3:3:16
#209J8J0RL|Big Steppa|3|15|2|5|3|5:3:3:14,2:2:0:18
#Y0UUGPRRU|Americanpatriot|4|15|2|5|1|23:3:1:13,2:2:0:18
#QP0CU0UC8|stage5yo|5|14|2|4|0|8:3:0:13,1:1:0:17
#GRRYCUJP8|crimpo|6|14|2|6|6|6:3:3:14,7:3:3:14
#RQCJR8JV|SurgeGold|7|14|2|4|3|21:3:3:13,2:1:0:18
#GJLRURGC2|Cole|8|14|1|2|1|23:2:1:13
#GRGGPPQ8J|Pam from HR|9|13|2|6|3|9:3:3:13,8:3:0:13
#8J2V8998|DE1|10|14|2|3|0|4:2:0:16,3:1:0:17
#GV80Y9L0Y|studkiller|11|14|2|6|6|11:3:3:13,10:3:3:14
#QLPQC0GQ0|Loading…|12|13|2|5|5|17:2:2:13,14:3:3:13
#P9JPJ80CG|Aye|13|13|2|6|4|17:3:1:13,20:3:3:13
#R00L0CY9C|MiniPekka|14|13|2|5|1|17:2:0:13,18:3:1:13
#GJ20RJ8RP|arius67'|15|13|2|6|6|15:3:3:13,16:3:3:13
#QLYP90RPV|Ste|16|13|2|6|6|25:3:3:13,13:3:3:13
#QJQVQ0GGR|lokmane|17|13|0|0|0|
#8L9J0R2QJ|SWAGMUFFIN90|18|13|2|3|0|2:1:0:18,3:2:0:17
#PRCQVCCV2|Brandon|19|13|2|5|5|19:3:3:13,18:2:2:13
#G82YL29Y0|gholey|20|13|2|6|0|30:3:0:13,22:3:0:13
#QGRPYC928|⚡️LSWreckless⚡️|21|13|0|0|0|
#YVCJC0VCQ|Marrow|22|13|2|6|6|8:3:3:13,12:3:3:13
#QLLPQV8VJ|uhlisuh|23|13|2|4|3|23:1:1:13,24:3:2:13
#R02R82YG9|DandyPickle|24|13|2|4|4|24:1:1:13,28:3:3:13
#QUJLUR02G|UNSTOPPABLE ADI|25|13|2|6|6|22:3:3:13,26:3:3:13
#R22Q89CCU|Stevie Wonder|26|12|0|0|0|
#R2GPPJ220|das|27|12|2|6|6|29:3:3:13,27:3:3:13
#QUQ0RUG29|rinz|28|11|1|3|3|30:3:3:13
#98VGCVCCC|Tretor|29|11|2|2|0|4:1:0:16,2:1:0:18
#QJL9ULYY0|high|30|11|0|0|0|
""", False, False),


("271426618","5/17/26","GEMBOX PATCH","30v30","""
#GQJUGLQRQ|stage6yo|1|16|2|6|3|1:3:3:17,2:3:0:15
#LC020U2Q|drybonez|2|16|2|3|2|2:1:0:15,3:2:2:16
#209J8J0RL|Big Steppa|3|15|2|6|4|3:3:1:16,5:3:3:15
#Y0UUGPRRU|Americanpatriot|4|15|2|6|6|4:3:3:15,6:3:3:15
#Q9UJG0RJP|Sumairu|5|14|2|4|0|5:1:0:15,6:3:0:15
#GYLQJRLQJ|madmax|6|14|0|0|0|
#GRRYCUJP8|crimpo|7|14|2|6|6|7:3:3:14,2:3:3:14
#QP0CU0UC8|stage5yo|8|14|2|4|0|5:2:0:15,4:2:0:15
#GJLRURGC2|Cole|9|14|2|6|6|9:3:3:14,10:3:3:14
#GRGGPPQ8J|Pam from HR|10|13|2|6|4|11:3:3:14,17:3:1:13
#8J2V8998|DE1|11|13|2|6|1|18:3:1:13,6:3:0:15
#GV80Y9L0Y|studkiller|12|13|2|6|6|12:3:3:13,23:3:3:14
#P9JPJ80CG|Aye|13|13|2|6|6|14:3:3:13,16:3:3:13
#PGLV2YQC|Kizaru|14|13|2|5|0|21:2:0:13,30:3:0:9
#R00L0CY9C|MiniPekka|15|13|2|6|6|15:3:3:13,13:3:3:13
#QYQU2JYYC|MR. ASURAN YT|16|13|0|0|0|
#GJ20RJ8RP|arius67'|17|13|2|5|3|17:2:2:13,21:3:1:13
#8L9J0R2QJ|SWAGMUFFIN90|18|13|1|0|0|2:0:0:15
#PRCQVCCV2|Brandon|19|13|2|3|1|19:1:1:13,26:2:0:13
#QGRPYC928|⚡️LSWreckless⚡️|20|13|2|6|5|20:3:3:13,19:3:2:13
#YVCJC0VCQ|Marrow|21|13|2|4|4|21:1:1:13,22:3:3:13
#QLLPQV8VJ|uhlisuh|22|13|2|5|1|26:3:1:13,21:2:0:13
#R0RV2P0U0|Pharah|23|13|2|5|2|21:2:1:13,25:3:1:13
#R02R82YG9|DandyPickle|24|13|2|3|3|24:1:1:13,25:2:2:13
#QUJLUR02G|UNSTOPPABLE ADI|25|13|2|5|4|18:2:2:13,24:3:2:13
#PQ98J82PR|F16|26|13|1|2|2|26:2:2:13
#R22Q89CCU|Stevie Wonder|27|12|2|6|6|27:3:3:13,28:3:3:12
#R2GPPJ220|das|28|12|2|6|5|29:3:2:13,30:3:3:9
#QUQ0RUG29|rinz|29|11|1|1|1|29:1:1:13
#98VGCVCCC|Tretor|30|11|1|1|0|6:1:0:15
""", False, False),


("271225938","5/15/26","12 DEC 2021","30v30","""
#GQJUGLQRQ|stage6yo|1|16|2|6|2|1:3:2:15,3:3:0:17
#LC020U2Q|drybonez|2|16|2|4|4|1:1:1:15,2:3:3:16
#209J8J0RL|Big Steppa|3|15|2|6|6|4:3:3:16,3:3:3:17
#Y0UUGPRRU|Americanpatriot|4|15|2|6|2|12:3:1:13,7:3:1:14
#Q9UJG0RJP|Sumairu|5|14|2|6|6|5:3:3:15,6:3:3:14
#GYLQJRLQJ|madmax|6|14|2|6|5|11:3:3:14,18:3:2:13
#QP0CU0UC8|stage5yo|7|14|2|3|0|1:1:0:15,3:2:0:17
#GRRYCUJP8|crimpo|8|14|2|6|3|8:3:3:15,2:3:0:16
#GJLRURGC2|Cole|9|14|2|6|6|9:3:3:15,10:3:3:14
#8J2V8998|DE1|10|13|2|4|0|12:2:0:13,7:2:0:14
#GRGGPPQ8J|Pam from HR|11|13|1|2|0|7:2:0:14
#GV80Y9L0Y|studkiller|12|13|2|5|5|12:2:2:13,16:3:3:13
#P9JPJ80CG|Aye|13|13|2|4|0|1:2:0:15,3:2:0:17
#PGLV2YQC|Kizaru|14|13|2|6|1|21:3:1:13,29:3:0:13
#R00L0CY9C|MiniPekka|15|13|2|6|6|15:3:3:13,13:3:3:13
#QYQU2JYYC|MR. ASURAN YT|16|13|2|6|2|24:3:1:13,19:3:1:13
#GJ20RJ8RP|arius67'|17|13|2|5|5|7:2:2:14,17:3:3:13
#8L9J0R2QJ|SWAGMUFFIN90|18|13|2|1|0|5:1:0:15,4:0:0:16
#PRCQVCCV2|Brandon|19|13|2|3|3|19:2:2:13,18:1:1:13
#QLLPQV8VJ|uhlisuh|20|13|2|5|1|26:3:1:13,24:2:0:13
#YVCJC0VCQ|Marrow|21|13|2|6|6|25:3:3:13,14:3:3:13
#R0RV2P0U0|Pharah|22|13|2|5|5|22:3:3:13,21:2:2:13
#QGRPYC928|⚡️LSWreckless⚡️|23|13|1|3|3|23:3:3:15
#R02R82YG9|DandyPickle|24|13|2|4|2|24:2:2:13,21:2:0:13
#QUJLUR02G|UNSTOPPABLE ADI|25|13|2|6|6|27:3:3:14,20:3:3:13
#PQ98J82PR|F16|26|12|1|2|2|26:2:2:13
#R22Q89CCU|Stevie Wonder|27|12|2|4|0|24:2:0:13,19:2:0:13
#R2GPPJ220|das|28|12|2|5|3|28:3:3:12,12:2:0:13
#98VGCVCCC|Tretor|29|11|2|0|0|6:0:0:14,3:0:0:17
#QJL9ULYY0|high|30|11|2|6|6|30:3:3:13,29:3:3:13
""", False, False),


("270965373","5/12/26","MiniMalizM","30v30","""
#GQJUGLQRQ|stage6yo|1|16|2|6|6|1:3:3:15,2:3:3:15
#209J8J0RL|Big Steppa|2|15|2|4|3|3:1:0:15,4:3:3:14
#Y0UUGPRRU|Americanpatriot|3|15|2|5|3|3:2:2:15,9:3:1:14
#Q9UJG0RJP|Sumairu|4|14|2|6|4|5:3:3:14,6:3:1:14
#GYLQJRLQJ|madmax|5|14|2|3|1|8:1:1:14,12:2:0:13
#GJLRURGC2|Cole|6|14|2|4|4|6:2:2:14,11:2:2:13
#GRRYCUJP8|crimpo|7|14|2|6|4|7:3:3:14,18:3:1:13
#8J2V8998|DE1|8|13|2|6|3|8:3:2:14,16:3:1:13
#GV80Y9L0Y|studkiller|9|13|2|4|4|9:2:2:14,12:2:2:13
#G8RG0JQPV|MALAYA|10|13|2|5|3|13:3:3:13,11:2:0:13
#QLPQC0GQ0|Loading…|11|13|2|4|2|12:2:0:13,15:2:2:13
#P9JPJ80CG|Aye|12|13|2|5|2|12:3:1:13,16:2:1:13
#QYQU2JYYC|MR. ASURAN YT|13|13|0|0|0|
#R00L0CY9C|MiniPekka|14|13|2|6|6|14:3:3:13,10:3:3:14
#Q2RR2UV0U|Lowkey09|15|13|0|0|0|
#8L9J0R2QJ|SWAGMUFFIN90|16|13|2|4|0|30:2:0:12,1:2:0:15
#PRCQVCCV2|Brandon|17|13|2|4|2|17:3:1:13,16:1:1:13
#YVCJC0VCQ|Marrow|18|13|2|4|4|18:2:2:13,17:2:2:13
#R0RV2P0U0|Pharah|19|13|1|3|3|27:3:3:13
#QLLPQV8VJ|uhlisuh|20|13|2|6|4|20:3:3:13,29:3:1:13
#QGRPYC928|⚡️LSWreckless⚡️|21|13|2|6|4|21:3:3:13,22:3:1:13
#R02R82YG9|DandyPickle|22|13|1|2|2|22:2:2:13
#QUJLUR02G|UNSTOPPABLE ADI|23|13|2|6|6|23:3:3:13,19:3:3:13
#PQ98J82PR|F16|24|12|2|6|5|24:3:3:13,28:3:2:12
#QRGG8UCCP|Hey|25|12|0|0|0|
#R22Q89CCU|Stevie Wonder|26|12|2|6|6|26:3:3:13,25:3:3:13
#QP08RGVPQ|MACK|27|12|0|0|0|
#R2GPPJ220|das|28|12|2|4|4|30:2:2:12,29:2:2:13
#QUQ0RUG29|rinz|29|11|1|1|1|28:1:1:12
#QJL9ULYY0|high|30|11|2|2|0|29:1:0:13,30:1:0:12
""", False, False),


("8Q0J0022Q","5/10/26","FarmLife26","30v30","""
#GQJUGLQRQ|stage6yo|1|16|1|3|3|1:3:3:17
#LC020U2Q|drybonez|2|16|1|3|3|2:3:3:14
#209J8J0RL|Big Steppa|3|15|1|3|3|3:3:3:14
#Y0UUGPRRU|Americanpatriot|4|15|1|3|3|4:3:3:14
#GYLQJRLQJ|madmax|5|14|1|3|3|5:3:3:15
#GJLRURGC2|Cole|6|14|1|3|3|6:3:3:14
#GRRYCUJP8|crimpo|7|13|1|3|3|17:3:3:13
#8J2V8998|DE1|8|13|1|2|2|8:2:2:14
#GRGGPPQ8J|Pam from HR|9|13|1|3|3|9:3:3:14
#GV80Y9L0Y|studkiller|10|13|1|3|3|10:3:3:13
#G8RG0JQPV|MALAYA|11|13|1|3|3|11:3:3:14
#QLPQC0GQ0|Loading…|12|13|1|2|2|12:2:2:13
#P9JPJ80CG|Aye|13|13|1|3|3|13:3:3:13
#PGLV2YQC|Kizaru|14|13|1|3|3|14:3:3:13
#QYQU2JYYC|MR. ASURAN YT|15|13|1|3|3|15:3:3:13
#R00L0CY9C|MiniPekka|16|13|1|3|3|16:3:3:13
#GJ20RJ8RP|arius67'|17|13|1|3|3|7:3:3:14
#8L9J0R2QJ|SWAGMUFFIN90|18|13|1|3|3|18:3:3:13
#PRCQVCCV2|Brandon|19|13|1|2|2|19:2:2:13
#YVCJC0VCQ|Marrow|20|13|1|3|3|20:3:3:13
#R0RV2P0U0|Pharah|21|13|1|3|3|21:3:3:13
#QLLPQV8VJ|uhlisuh|22|13|1|3|3|22:3:3:13
#QGRPYC928|⚡️LSWreckless⚡️|23|13|1|3|3|23:3:3:13
#R02R82YG9|DandyPickle|24|13|1|1|1|24:1:1:13
#QUJLUR02G|UNSTOPPABLE ADI|25|12|1|3|3|25:3:3:14
#PQ98J82PR|F16|26|12|1|2|2|26:2:2:13
#R22Q89CCU|Stevie Wonder|27|12|1|3|3|27:3:3:13
#R2GPPJ220|das|28|12|1|1|1|28:1:1:13
#QUQ0RUG29|rinz|29|11|1|1|1|29:1:1:13
#QJL9ULYY0|high|30|11|1|2|2|30:2:2:12
""", False, True),


("8Q0G02CGY","5/9/26","((( VSV WAR )))","30v30","""
#GQJUGLQRQ|stage6yo|1|16|1|3|3|1:3:3:16
#LC020U2Q|drybonez|2|16|1|3|3|2:3:3:16
#209J8J0RL|Big Steppa|3|15|1|3|3|3:3:3:15
#Y0UUGPRRU|Americanpatriot|4|15|1|3|3|4:3:3:15
#GYLQJRLQJ|madmax|5|14|1|1|1|5:1:1:15
#GJLRURGC2|Cole|6|14|1|3|3|6:3:3:15
#GRRYCUJP8|crimpo|7|13|1|3|3|7:3:3:15
#8J2V8998|DE1|8|13|1|2|2|8:2:2:15
#GRGGPPQ8J|Pam from HR|9|13|1|3|3|9:3:3:15
#G8RG0JQPV|MALAYA|10|13|1|2|2|10:2:2:15
#GV80Y9L0Y|studkiller|11|13|1|3|3|11:3:3:14
#QLPQC0GQ0|Loading…|12|13|1|2|2|12:2:2:14
#P9JPJ80CG|Aye|13|13|1|2|2|13:2:2:14
#PGLV2YQC|Kizaru|14|13|1|2|2|14:2:2:14
#QYQU2JYYC|MR. ASURAN YT|15|13|1|3|3|15:3:3:14
#R00L0CY9C|MiniPekka|16|13|1|2|2|16:2:2:14
#GJ20RJ8RP|arius67'|17|13|1|2|2|17:2:2:14
#8L9J0R2QJ|SWAGMUFFIN90|18|13|1|3|3|18:3:3:13
#PRCQVCCV2|Brandon|19|13|1|3|3|19:3:3:13
#YVCJC0VCQ|Marrow|20|13|1|3|3|20:3:3:10
#QLLPQV8VJ|uhlisuh|21|13|1|3|3|21:3:3:10
#QGRPYC928|⚡️LSWreckless⚡️|22|13|1|3|3|22:3:3:10
#R02R82YG9|DandyPickle|23|13|1|3|3|23:3:3:9
#R0RV2P0U0|Pharah|24|13|1|3|3|24:3:3:9
#QUJLUR02G|UNSTOPPABLE ADI|25|12|1|3|3|25:3:3:8
#PQ98J82PR|F16|26|12|1|3|3|26:3:3:8
#R22Q89CCU|Stevie Wonder|27|12|0|0|0|
#R2GPPJ220|das|28|12|1|3|3|28:3:3:7
#QUQ0RUG29|rinz|29|11|1|3|3|29:3:3:6
#QJL9ULYY0|high|30|11|1|3|3|30:3:3:6
""", False, True),


("8Q0L0VR82","5/8/26","SK¥ W@rriORS","30v30","""
#GQJUGLQRQ|stage6yo|1|16|1|3|3|1:3:3:15
#LC020U2Q|drybonez|2|16|1|2|2|2:2:2:15
#209J8J0RL|Big Steppa|3|15|1|3|3|3:3:3:16
#Y0UUGPRRU|Americanpatriot|4|15|1|3|3|4:3:3:14
#GYLQJRLQJ|madmax|5|14|1|3|3|5:3:3:14
#GRRYCUJP8|crimpo|6|13|1|3|3|6:3:3:14
#8J2V8998|DE1|7|13|1|3|3|7:3:3:14
#GRGGPPQ8J|Pam from HR|8|13|1|3|3|8:3:3:13
#QP0CU0UC8|stage5yo|9|13|1|1|1|9:1:1:13
#G8RG0JQPV|MALAYA|10|13|1|3|3|10:3:3:13
#GV80Y9L0Y|studkiller|11|13|1|3|3|11:3:3:13
#GJLRURGC2|Cole|12|14|1|3|3|12:3:3:13
#QLPQC0GQ0|Loading…|13|13|1|3|3|13:3:3:13
#P9JPJ80CG|Aye|14|13|1|3|3|17:3:3:13
#PGLV2YQC|Kizaru|15|13|1|3|3|15:3:3:13
#QYQU2JYYC|MR. ASURAN YT|16|13|1|3|3|16:3:3:13
#GJ20RJ8RP|arius67'|17|13|1|3|3|14:3:3:13
#R00L0CY9C|MiniPekka|18|13|1|3|3|18:3:3:13
#PRCQVCCV2|Brandon|19|13|1|3|3|19:3:3:12
#YVCJC0VCQ|Marrow|20|13|1|3|3|20:3:3:12
#QLLPQV8VJ|uhlisuh|21|13|1|3|3|21:3:3:12
#QGRPYC928|⚡️LSWreckless⚡️|22|13|1|2|2|22:2:2:12
#R02R82YG9|DandyPickle|23|13|1|3|3|23:3:3:12
#R0RV2P0U0|Pharah|24|13|1|3|3|24:3:3:12
#QUJLUR02G|UNSTOPPABLE ADI|25|12|1|3|3|25:3:3:12
#PQ98J82PR|F16|26|12|1|3|3|26:3:3:13
#R22Q89CCU|Stevie Wonder|27|12|1|3|3|27:3:3:11
#R2GPPJ220|das|28|12|1|3|3|28:3:3:11
#QUQ0RUG29|rinz|29|11|1|3|3|29:3:3:11
#QJL9ULYY0|high|30|11|1|3|3|30:3:3:9
""", False, True),


("8Q0P0CYLR","5/7/26","UZB","30v30","""
#GQJUGLQRQ|stage6yo|1|16|1|3|3|1:3:3:16
#LC020U2Q|drybonez|2|16|1|3|3|2:3:3:17
#209J8J0RL|Big Steppa|3|15|1|3|3|3:3:3:15
#Y0UUGPRRU|Americanpatriot|4|15|1|1|1|4:1:1:15
#GYLQJRLQJ|madmax|5|14|1|1|1|5:1:1:15
#GRRYCUJP8|crimpo|6|13|1|3|3|6:3:3:17
#GRGGPPQ8J|Pam from HR|7|13|1|3|3|7:3:3:16
#8J2V8998|DE1|8|13|1|3|3|8:3:3:15
#QP0CU0UC8|stage5yo|9|13|1|2|2|9:2:2:14
#G8RG0JQPV|MALAYA|10|13|1|3|3|10:3:3:14
#GV80Y9L0Y|studkiller|11|13|1|3|3|11:3:3:13
#GJLRURGC2|Cole|12|13|1|3|3|12:3:3:13
#QLPQC0GQ0|Loading…|13|13|1|2|2|13:2:2:13
#P9JPJ80CG|Aye|14|13|1|3|3|14:3:3:13
#PGLV2YQC|Kizaru|15|13|1|3|3|15:3:3:13
#QYQU2JYYC|MR. ASURAN YT|16|13|1|3|3|16:3:3:13
#R00L0CY9C|MiniPekka|17|13|1|3|3|17:3:3:14
#GJ20RJ8RP|arius67'|18|13|1|3|3|18:3:3:13
#PRCQVCCV2|Brandon|19|13|1|3|3|19:3:3:13
#YVCJC0VCQ|Marrow|20|13|1|3|3|20:3:3:13
#QGRPYC928|⚡️LSWreckless⚡️|21|13|1|3|3|21:3:3:13
#QLLPQV8VJ|uhlisuh|22|13|1|3|3|22:3:3:13
#R02R82YG9|DandyPickle|23|13|1|3|3|23:3:3:12
#R0RV2P0U0|Pharah|24|13|1|3|3|24:3:3:13
#QUJLUR02G|UNSTOPPABLE ADI|25|12|1|3|3|25:3:3:12
#PQ98J82PR|F16|26|12|1|3|3|26:3:3:12
#R22Q89CCU|Stevie Wonder|27|12|1|3|3|27:3:3:11
#R2GPPJ220|das|28|12|1|3|3|28:3:3:11
#QUQ0RUG29|rinz|29|11|1|3|3|29:3:3:11
#QJL9ULYY0|high|30|11|1|3|3|30:3:3:11
""", False, True),


("8Q0882R82","5/6/26","ClaSHonDeo","30v30","""
#GQJUGLQRQ|stage6yo|1|16|1|3|3|1:3:3:16
#LC020U2Q|drybonez|2|16|1|2|2|2:2:2:15
#209J8J0RL|Big Steppa|3|15|1|3|3|3:3:3:14
#Y0UUGPRRU|Americanpatriot|4|15|1|3|3|4:3:3:15
#GYLQJRLQJ|madmax|5|14|1|3|3|5:3:3:13
#GRRYCUJP8|crimpo|6|13|1|3|3|6:3:3:13
#GRGGPPQ8J|Pam from HR|7|13|1|3|3|7:3:3:13
#8J2V8998|DE1|8|13|1|3|3|8:3:3:13
#G8RG0JQPV|MALAYA|9|13|1|3|3|9:3:3:13
#GV80Y9L0Y|studkiller|10|13|1|3|3|10:3:3:13
#GJLRURGC2|Cole|11|13|1|3|3|11:3:3:13
#QLPQC0GQ0|Loading…|12|13|1|3|3|12:3:3:13
#P9JPJ80CG|Aye|13|13|1|3|3|13:3:3:13
#PGLV2YQC|Kizaru|14|13|1|3|3|14:3:3:13
#QYQU2JYYC|MR. ASURAN YT|15|13|1|3|3|15:3:3:13
#Q2RR2UV0U|Lowkey09|16|13|0|0|0|
#R00L0CY9C|MiniPekka|17|13|1|3|3|17:3:3:13
#GJ20RJ8RP|arius67'|18|13|1|3|3|18:3:3:13
#8L9J0R2QJ|SWAGMUFFIN90|19|13|0|0|0|
#PRCQVCCV2|Brandon|20|13|1|3|3|20:3:3:13
#YVCJC0VCQ|Marrow|21|13|1|3|3|21:3:3:13
#QLLPQV8VJ|uhlisuh|22|13|1|3|3|22:3:3:13
#QGRPYC928|⚡️LSWreckless⚡️|23|13|1|3|3|23:3:3:13
#R02R82YG9|DandyPickle|24|13|1|2|2|24:2:2:13
#R0RV2P0U0|Pharah|25|13|1|3|3|25:3:3:12
#QUJLUR02G|UNSTOPPABLE ADI|26|12|1|3|3|26:3:3:12
#QRGG8UCCP|Hey|27|12|0|0|0|
#PQ98J82PR|F16|28|12|1|3|3|28:3:3:12
#R22Q89CCU|Stevie Wonder|29|12|1|3|3|29:3:3:12
#R2GPPJ220|das|30|12|1|3|3|30:3:3:10
""", False, True),


("8Q0020RCC","5/5/26","charaktala boys","30v30","""
#GQJUGLQRQ|stage6yo|1|16|1|3|3|1:3:3:17
#LC020U2Q|drybonez|2|16|1|2|2|2:2:2:16
#209J8J0RL|Big Steppa|3|15|1|3|3|3:3:3:16
#Y0UUGPRRU|Americanpatriot|4|15|1|3|3|4:3:3:15
#8GVVCRRJL|jk|5|14|1|3|3|5:3:3:15
#GYLQJRLQJ|madmax|6|14|1|3|3|29:3:3:16
#GRGGPPQ8J|Pam from HR|7|13|1|3|3|7:3:3:15
#GRRYCUJP8|crimpo|8|13|1|3|3|8:3:3:14
#8J2V8998|DE1|9|13|1|2|2|9:2:2:14
#QP0CU0UC8|stage5yo|10|13|1|2|2|10:2:2:14
#G8RG0JQPV|MALAYA|11|13|1|2|2|11:2:2:14
#GJLRURGC2|Cole|12|13|1|3|3|12:3:3:14
#GV80Y9L0Y|studkiller|13|13|1|1|1|13:1:1:14
#QLPQC0GQ0|Loading…|14|13|1|3|3|14:3:3:13
#P9JPJ80CG|Aye|15|13|1|3|3|15:3:3:13
#PGLV2YQC|Kizaru|16|13|1|3|3|16:3:3:13
#QYQU2JYYC|MR. ASURAN YT|17|13|1|3|3|17:3:3:13
#R00L0CY9C|MiniPekka|18|13|1|3|3|18:3:3:12
#GJ20RJ8RP|arius67'|19|13|1|3|3|19:3:3:12
#YVCJC0VCQ|Marrow|20|13|1|3|3|20:3:3:12
#QLLPQV8VJ|uhlisuh|21|13|1|3|3|21:3:3:11
#QGRPYC928|⚡️LSWreckless⚡️|22|13|1|3|3|22:3:3:12
#R02R82YG9|DandyPickle|23|13|1|3|3|25:3:3:11
#R0RV2P0U0|Pharah|24|13|1|3|0|29:3:0:11
#QUJLUR02G|UNSTOPPABLE ADI|25|12|1|3|0|25:3:0:11
#PQ98J82PR|F16|26|12|1|3|0|29:3:0:11
#R22Q89CCU|Stevie Wonder|27|12|1|3|0|29:3:0:10
#QP08RGVPQ|MACK|28|12|0|0|0|
#R2GPPJ220|das|29|12|1|3|0|29:3:0:10
#QUQ0RUG29|rinz|30|11|0|0|0|
""", False, True),


("8LVUPY0R9","5/4/26","ViTALiTY","30v30","""
#GQJUGLQRQ|stage6yo|1|16|1|3|3|1:3:3:18
#LC020U2Q|drybonez|2|16|1|1|1|2:1:1:16
#209J8J0RL|Big Steppa|3|15|1|3|3|3:3:3:15
#Y0UUGPRRU|Americanpatriot|4|15|1|3|3|4:3:3:15
#8GVVCRRJL|jk|5|14|1|3|3|5:3:3:16
#GYLQJRLQJ|madmax|6|14|1|3|3|6:3:3:13
#GRGGPPQ8J|Pam from HR|7|13|1|3|3|7:3:3:13
#GRRYCUJP8|crimpo|8|13|1|3|3|8:3:3:13
#8J2V8998|DE1|9|13|1|3|3|9:3:3:13
#QP0CU0UC8|stage5yo|10|13|1|3|3|10:3:3:13
#G8RG0JQPV|MALAYA|11|13|1|3|3|11:3:3:12
#GJLRURGC2|Cole|12|13|1|3|3|12:3:3:12
#GV80Y9L0Y|studkiller|13|13|1|3|3|13:3:3:12
#QLPQC0GQ0|Loading…|14|13|1|3|3|14:3:3:13
#P9JPJ80CG|Aye|15|13|1|3|3|15:3:3:12
#PGLV2YQC|Kizaru|16|13|1|3|3|16:3:3:12
#QYQU2JYYC|MR. ASURAN YT|17|13|1|3|3|17:3:3:12
#R00L0CY9C|MiniPekka|18|13|1|3|3|18:3:3:12
#Q2RR2UV0U|Lowkey09|19|13|1|3|3|19:3:3:12
#GJ20RJ8RP|arius67'|20|13|1|3|3|20:3:3:12
#8L9J0R2QJ|SWAGMUFFIN90|21|13|1|3|3|21:3:3:12
#PRCQVCCV2|Brandon|22|13|1|3|3|22:3:3:12
#YVCJC0VCQ|Marrow|23|13|1|3|3|23:3:3:12
#QLLPQV8VJ|uhlisuh|24|13|1|3|3|24:3:3:12
#R02R82YG9|DandyPickle|25|13|1|3|3|25:3:3:12
#QGRPYC928|⚡️LSWreckless⚡️|26|13|1|3|3|26:3:3:12
#QUJLUR02G|UNSTOPPABLE ADI|27|12|1|3|3|27:3:3:11
#QRGG8UCCP|Hey|28|12|1|3|3|28:3:3:11
#PQ98J82PR|F16|29|12|1|3|3|29:3:3:11
#R22Q89CCU|Stevie Wonder|30|12|1|3|3|30:3:3:11
""", False, True),


("270475341","5/1/26","GOAT","30v30","""
#GQJUGLQRQ|stage6yo|1|16|1|3|3|1:3:3:17
#LC020U2Q|drybonez|2|16|2|6|6|4:3:3:15,5:3:3:15
#Y0UUGPRRU|Americanpatriot|3|15|2|6|4|7:3:3:14,20:3:1:13
#Q92PVY0QC|JON JONES⁶⁶⁶TS®|4|15|2|6|6|2:3:3:15,3:3:3:15
#QUYYQPRQC|⭐J⭐S⭐¹|5|14|2|5|2|6:3:2:14,1:2:0:17
#GRGGPPQ8J|Pam from HR|6|13|2|6|6|8:3:3:13,19:3:3:13
#GRRYCUJP8|crimpo|7|13|2|6|4|11:3:1:13,9:3:3:13
#8J2V8998|DE1|8|13|2|4|0|4:2:0:15,5:2:0:15
#QP0CU0UC8|stage5yo|9|13|0|0|0|
#G8RG0JQPV|MALAYA|10|13|2|6|6|14:3:3:13,15:3:3:13
#GJLRURGC2|Cole|11|13|2|6|6|12:3:3:13,10:3:3:13
#LCUG8PUYC|Blue NINJA|12|13|0|0|0|
#GV80Y9L0Y|studkiller|13|13|2|5|5|13:3:3:13,11:2:2:13
#P9JPJ80CG|Aye|14|13|2|5|0|19:2:0:13,20:3:0:13
#PGLV2YQC|Kizaru|15|13|2|6|4|18:3:3:13,21:3:1:13
#QYQU2JYYC|MR. ASURAN YT|16|13|0|0|0|
#R00L0CY9C|MiniPekka|17|13|2|6|0|17:3:0:13,15:3:0:13
#GJ20RJ8RP|arius67'|18|13|2|4|4|6:1:1:14,16:3:3:13
#8L9J0R2QJ|SWAGMUFFIN90|19|13|2|2|0|5:1:0:15,4:1:0:15
#PRCQVCCV2|Brandon|20|13|2|4|2|20:2:2:13,21:2:0:13
#YVCJC0VCQ|Marrow|21|13|2|6|6|23:3:3:13,24:3:3:13
#QLLPQV8VJ|uhlisuh|22|13|2|4|3|22:3:3:13,20:1:0:13
#R02R82YG9|DandyPickle|23|13|2|5|5|25:3:3:13,21:2:2:13
#GLR9PCLCJ|Jack|24|13|0|0|0|
#QUJLUR02G|UNSTOPPABLE ADI|25|12|2|6|6|26:3:3:12,17:3:3:13
#R22Q89CCU|Stevie Wonder|26|12|1|3|1|30:3:1:11
#R2GPPJ220|das|27|11|2|6|6|28:3:3:11,27:3:3:12
#QUQ0RUG29|rinz|28|11|2|5|5|30:2:2:11,29:3:3:11
#98VGCVCCC|Tretor|29|11|2|6|0|20:3:0:13,19:3:0:13
#QJL9ULYY0|high|30|11|2|6|0|30:3:0:11,29:3:0:11
""", False, False),


("270286010","4/29/26","Krasavchiki","30v30","""
#GQJUGLQRQ|stage6yo|1|16|2|6|6|5:3:3:13,7:3:3:14
#Y0UUGPRRU|Americanpatriot|2|15|2|6|6|2:3:3:14,3:3:3:15
#Q92PVY0QC|JON JONES⁶⁶⁶TS®|3|15|2|6|6|4:3:3:13,1:3:3:16
#GRGGPPQ8J|Pam from HR|4|13|2|6|4|20:3:1:13,27:3:3:12
#GRRYCUJP8|crimpo|5|13|2|6|6|6:3:3:13,8:3:3:13
#QP0CU0UC8|stage5yo|6|13|2|6|6|9:3:3:13,10:3:3:13
#8J2V8998|DE1|7|13|2|2|0|2:0:0:14,3:2:0:15
#G8RG0JQPV|MALAYA|8|13|2|6|6|14:3:3:13,15:3:3:13
#GJLRURGC2|Cole|9|13|0|0|0|
#LCUG8PUYC|Blue NINJA|10|13|2|1|0|2:0:0:14,3:1:0:15
#P9JPJ80CG|Aye|11|13|2|4|0|4:3:0:13,5:1:0:13
#GV80Y9L0Y|studkiller|12|13|2|6|6|12:3:3:13,11:3:3:13
#PGLV2YQC|Kizaru|13|13|2|6|3|13:3:3:13,30:3:0:11
#QYQU2JYYC|MR. ASURAN YT|14|13|2|2|0|2:1:0:14,1:1:0:16
#Q2RR2UV0U|Lowkey09|15|13|0|0|0|
#R00L0CY9C|MiniPekka|16|13|2|6|6|16:3:3:13,17:3:3:13
#8L9J0R2QJ|SWAGMUFFIN90|17|13|2|1|0|2:1:0:14,1:0:0:16
#PRCQVCCV2|Brandon|18|13|2|5|3|18:3:3:13,20:2:0:13
#YVCJC0VCQ|Marrow|19|13|2|3|0|11:2:0:13,18:1:0:13
#R02R82YG9|DandyPickle|20|13|2|5|5|20:2:2:13,24:3:3:12
#QGRPYC928|⚡️LSWreckless⚡️|21|12|2|6|6|21:3:3:13,22:3:3:12
#QUJLUR02G|UNSTOPPABLE ADI|22|12|2|6|6|19:3:3:13,23:3:3:13
#GLR9PCLCJ|Jack|23|12|0|0|0|
#QRGG8UCCP|Hey|24|12|0|0|0|
#R22Q89CCU|Stevie Wonder|25|12|2|6|6|25:3:3:12,26:3:3:12
#9LL9VRPJ2|pickledpigeon23|26|12|0|0|0|
#R2GPPJ220|das|27|11|2|6|6|29:3:3:11,28:3:3:12
#QUQ0RUG29|rinz|28|11|1|3|3|30:3:3:11
#98VGCVCCC|Tretor|29|11|2|5|0|22:3:0:12,7:2:0:14
#QJL9ULYY0|high|30|11|2|6|0|30:3:0:11,29:3:0:11
""", False, False),


("270045813","4/27/26","Bangladesh kin","35v35","""
#GCGV28J82|PsychoHaze16|1|15|0|0|0|
#LC020U2Q|drybonez|2|15|2|5|5|4:3:3:16,2:2:2:17
#Y0UUGPRRU|Americanpatriot|3|15|2|4|4|3:2:2:17,1:2:2:16
#209J8J0RL|Big Steppa|4|15|2|6|2|10:3:1:13,13:3:1:13
#Q92PVY0QC|JON JONES⁶⁶⁶TS®|5|15|2|6|6|5:3:3:17,6:3:3:15
#QLG889P8J|ridge|6|14|0|0|0|
#GRGGPPQ8J|Pam from HR|7|13|2|6|6|16:3:3:13,17:3:3:13
#GRRYCUJP8|crimpo|8|13|2|6|6|8:3:3:14,7:3:3:16
#8J2V8998|DE1|9|13|2|6|5|9:3:3:16,31:3:2:12
#G8RG0JQPV|MALAYA|10|13|2|6|6|11:3:3:13,12:3:3:13
#GJLRURGC2|Cole|11|13|2|6|2|20:3:1:13,21:3:1:13
#LCUG8PUYC|Blue NINJA|12|13|2|5|3|18:2:2:13,23:3:1:13
#QLPQC0GQ0|Loading…|13|13|2|4|4|13:2:2:13,10:2:2:13
#P9JPJ80CG|Aye|14|13|2|5|1|14:3:1:13,13:2:0:13
#GV80Y9L0Y|studkiller|15|13|2|5|5|15:3:3:13,14:2:2:13
#PGLV2YQC|Kizaru|16|13|2|6|4|30:3:2:13,22:3:2:13
#Q2RR2UV0U|Lowkey09|17|13|0|0|0|
#QYQU2JYYC|MR. ASURAN YT|18|13|2|4|0|3:2:0:17,2:2:0:17
#8L9J0R2QJ|SWAGMUFFIN90|19|13|2|5|1|18:3:1:13,3:2:0:17
#R00L0CY9C|MiniPekka|20|13|2|5|5|20:2:2:13,19:3:3:13
#PRCQVCCV2|Brandon|21|13|2|4|2|21:2:2:13,18:2:0:13
#QLLPQV8VJ|uhlisuh|22|13|2|4|3|22:1:1:13,32:3:2:12
#YVCJC0VCQ|Marrow|23|13|2|4|4|23:1:1:13,28:3:3:12
#R02R82YG9|DandyPickle|24|13|2|4|3|23:2:1:13,29:2:2:12
#QUJLUR02G|UNSTOPPABLE ADI|25|12|2|6|6|25:3:3:14,26:3:3:13
#QGRPYC928|⚡️LSWreckless⚡️|26|12|2|6|6|27:3:3:12,24:3:3:13
#GLR9PCLCJ|Jack|27|12|0|0|0|
#QRGG8UCCP|Hey|28|12|0|0|0|
#R22Q89CCU|Stevie Wonder|29|12|2|5|1|29:3:1:12,23:2:0:13
#9LL9VRPJ2|pickledpigeon23|30|12|2|4|4|34:1:1:12,33:3:3:13
#QP08RGVPQ|MACK|31|12|2|4|2|34:3:2:12,31:1:0:12
#R2GPPJ220|das|32|11|2|2|1|32:1:1:12,30:1:0:13
#QUQ0RUG29|rinz|33|11|2|4|4|30:1:1:13,35:3:3:11
#98VGCVCCC|Tretor|34|11|2|3|0|20:1:0:13,22:2:0:13
#QJL9ULYY0|high|35|11|2|2|1|32:1:0:12,31:1:1:12
""", False, False),


("269790839","4/25/26","البارون","35v35","""
#GQJUGLQRQ|stage6yo|1|16|2|6|6|1:3:3:17,6:3:3:14
#GCGV28J82|PsychoHaze16|2|15|2|6|6|2:3:3:18,5:3:3:14
#LC020U2Q|drybonez|3|15|2|4|3|3:3:3:15,2:1:0:18
#Y0UUGPRRU|Americanpatriot|4|15|2|6|4|4:3:3:14,13:3:1:13
#209J8J0RL|Big Steppa|5|14|2|3|0|1:1:0:17,3:2:0:15
#P8QVULP2R|Dragon|6|14|0|0|0|
#QLG889P8J|ridge|7|14|0|0|0|
#GRGGPPQ8J|Pam from HR|8|13|2|6|3|24:3:2:13,16:3:1:13
#QP0CU0UC8|stage5yo|9|13|0|0|0|
#8J2V8998|DE1|10|13|2|4|3|16:2:1:13,19:2:2:14
#GRRYCUJP8|crimpo|11|13|2|6|6|9:3:3:13,10:3:3:13
#G8RG0JQPV|MALAYA|12|13|2|6|6|12:3:3:13,11:3:3:13
#GJLRURGC2|Cole|13|13|2|4|4|13:1:1:13,14:3:3:13
#LCUG8PUYC|Blue NINJA|14|13|2|5|1|15:3:1:13,16:2:0:13
#QLPQC0GQ0|Loading…|15|13|2|4|4|15:2:2:13,8:2:2:13
#P9JPJ80CG|Aye|16|13|2|3|2|16:1:1:13,13:2:1:13
#PGLV2YQC|Kizaru|17|13|2|4|1|13:1:0:13,28:3:1:13
#QYQU2JYYC|MR. ASURAN YT|18|13|2|6|4|18:3:3:13,19:3:1:14
#8L9J0R2QJ|SWAGMUFFIN90|19|13|0|0|0|
#GJ20RJ8RP|arius67'|20|13|2|6|4|7:3:3:14,8:3:1:13
#R00L0CY9C|MiniPekka|21|13|2|6|6|20:3:3:13,17:3:3:13
#PRCQVCCV2|Brandon|22|13|2|5|3|22:2:2:13,26:3:1:12
#YVCJC0VCQ|Marrow|23|13|2|6|0|21:3:0:14,24:3:0:13
#QUJLUR02G|UNSTOPPABLE ADI|24|12|2|4|4|24:1:1:13,23:3:3:13
#QGRPYC928|⚡️LSWreckless⚡️|25|12|2|5|5|25:3:3:12,26:2:2:12
#R0RV2P0U0|Pharah|26|12|2|3|0|22:2:0:13,19:1:0:14
#R02R82YG9|DandyPickle|27|13|2|4|0|22:2:0:13,16:2:0:13
#PQ98J82PR|F16|28|12|2|6|6|21:3:3:14,27:3:3:12
#R22Q89CCU|Stevie Wonder|29|12|2|5|1|22:3:1:13,16:2:0:13
#QP08RGVPQ|MACK|30|12|2|6|4|33:3:3:11,29:3:1:12
#9LL9VRPJ2|pickledpigeon23|31|12|2|4|4|29:2:2:12,28:2:2:13
#R2GPPJ220|das|32|11|2|6|6|31:3:3:11,32:3:3:11
#QUQ0RUG29|rinz|33|11|2|6|6|34:3:3:11,30:3:3:13
#98VGCVCCC|Tretor|34|11|0|0|0|
#QJL9ULYY0|high|35|10|2|5|3|35:3:3:7,34:2:0:11
""", False, False),


("269536451","4/22/26","Bandung #1","35v35","""
#GQJUGLQRQ|stage6yo|1|16|2|6|4|1:3:3:17,2:3:1:15
#LC020U2Q|drybonez|2|15|2|6|4|5:3:3:14,4:3:1:14
#GCGV28J82|PsychoHaze16|3|15|2|6|6|3:3:3:17,7:3:3:14
#Y0UUGPRRU|Americanpatriot|4|15|2|4|4|4:2:2:14,2:2:2:15
#QLG889P8J|ridge|5|14|0|0|0|
#GRGGPPQ8J|Pam from HR|6|13|2|6|4|6:3:3:15,18:3:1:13
#YVJ8J28JQ|cameron|7|13|0|0|0|
#GRRYCUJP8|crimpo|8|13|2|6|6|8:3:3:13,10:3:3:13
#8J2V8998|DE1|9|13|2|5|3|18:2:2:13,16:3:1:13
#G8RG0JQPV|MALAYA|10|13|2|6|6|11:3:3:13,12:3:3:13
#GJLRURGC2|Cole|11|13|2|6|6|14:3:3:13,17:3:3:13
#LCUG8PUYC|Blue NINJA|12|13|2|6|2|20:3:1:13,19:3:1:13
#QLPQC0GQ0|Loading…|13|13|2|4|4|13:1:1:13,9:3:3:13
#P9JPJ80CG|Aye|14|13|2|6|4|15:3:2:13,13:3:2:13
#PGLV2YQC|Kizaru|15|13|2|4|1|15:1:1:13,32:3:0:12
#Q2RR2UV0U|Lowkey09|16|13|2|4|2|16:2:2:13,30:2:0:12
#QYQU2JYYC|MR. ASURAN YT|17|13|2|5|1|21:3:1:13,2:2:0:15
#8L9J0R2QJ|SWAGMUFFIN90|18|13|2|4|0|6:2:0:15,7:2:0:14
#PRCQVCCV2|Brandon|19|13|2|4|2|19:2:2:13,20:2:0:13
#QY2RUL9LP|Lord-Aizen|20|13|0|0|0|
#QLLPQV8VJ|uhlisuh|21|13|2|4|2|21:2:2:13,26:2:0:12
#R00L0CY9C|MiniPekka|22|12|2|5|2|20:2:1:13,22:3:1:13
#YVCJC0VCQ|Marrow|23|12|2|6|5|23:3:3:13,24:3:2:13
#QUJLUR02G|UNSTOPPABLE ADI|24|12|2|3|3|22:2:2:13,20:1:1:13
#R0RV2P0U0|Pharah|25|12|2|5|5|25:2:2:12,29:3:3:12
#QGRPYC928|⚡️LSWreckless⚡️|26|12|2|6|2|26:3:1:12,25:3:1:12
#GLR9PCLCJ|Jack|27|12|0|0|0|
#R02R82YG9|DandyPickle|28|12|2|5|5|27:3:3:12,26:2:2:12
#QRGG8UCCP|Hey|29|12|1|3|3|31:3:3:12
#R22Q89CCU|Stevie Wonder|30|12|2|6|6|30:3:3:12,28:3:3:12
#QP08RGVPQ|MACK|31|12|1|3|3|32:3:3:12
#9LL9VRPJ2|pickledpigeon23|32|12|2|4|4|35:3:3:7,24:1:1:13
#R2GPPJ220|das|33|11|2|6|3|33:3:3:11,32:3:0:12
#QUQ0RUG29|rinz|34|11|1|3|3|34:3:3:8
#98VGCVCCC|Tretor|35|11|2|5|0|30:3:0:12,28:2:0:12
""", False, False),


("269261532","4/20/26","КлАн НоГи","30v30","""
#GQJUGLQRQ|stage6yo|1|16|2|5|5|1:2:2:16,2:3:3:15
#Y0UUGPRRU|Americanpatriot|2|15|2|4|0|1:1:0:16,2:3:0:15
#209J8J0RL|Big Steppa|3|14|2|6|5|6:3:3:13,9:3:2:14
#QLG889P8J|ridge|4|14|2|5|5|4:2:2:14,7:3:3:13
#GCGV28J82|PsychoHaze16|5|15|2|6|6|5:3:3:14,3:3:3:14
#GRGGPPQ8J|Pam from HR|6|13|2|6|2|13:3:1:13,18:3:1:13
#YVJ8J28JQ|cameron|7|13|0|0|0|
#GRRYCUJP8|crimpo|8|13|2|6|4|8:3:3:14,4:3:1:14
#8J2V8998|DE1|9|13|2|6|2|16:3:1:13,15:3:1:13
#G8RG0JQPV|MALAYA|10|13|2|6|2|10:3:1:13,12:3:1:13
#2YV2YUQ2U|Jaedine|11|14|0|0|0|
#GJLRURGC2|Cole|12|13|2|5|0|15:3:0:13,10:2:0:13
#P9JPJ80CG|Aye|13|13|2|2|0|1:1:0:16,2:1:0:15
#QLPQC0GQ0|Loading…|14|13|2|5|5|14:3:3:13,10:2:2:13
#PGLV2YQC|Kizaru|15|13|2|5|3|16:2:2:13,29:3:1:12
#QYQU2JYYC|MR. ASURAN YT|16|13|2|5|5|12:2:2:13,25:3:3:13
#GV80Y9L0Y|studkiller|17|13|2|6|6|17:3:3:13,11:3:3:13
#PRCQVCCV2|Brandon|18|13|2|5|3|18:2:2:13,22:3:1:13
#QY2RUL9LP|Lord-Aizen|19|13|2|4|4|19:3:3:13,9:1:1:14
#QLLPQV8VJ|uhlisuh|20|13|2|6|4|20:3:3:13,23:3:1:13
#R00L0CY9C|MiniPekka|21|12|2|5|5|21:3:3:13,15:2:2:13
#QUJLUR02G|UNSTOPPABLE ADI|22|12|2|5|5|22:2:2:13,24:3:3:12
#R02R82YG9|DandyPickle|23|12|2|4|3|23:2:2:13,29:2:1:12
#QGRPYC928|⚡️LSWreckless⚡️|24|12|2|4|2|18:2:0:13,13:2:2:13
#R22Q89CCU|Stevie Wonder|25|12|2|6|6|27:3:3:12,28:3:3:12
#QP08RGVPQ|MACK|26|12|2|6|5|26:3:3:12,30:3:2:12
#Q8QQ8RJP9|tyraniann|27|12|0|0|0|
#R2GPPJ220|das|28|11|2|2|1|30:1:1:12,29:1:0:12
#QUQ0RUG29|rinz|29|11|1|1|1|29:1:1:12
#QJL9ULYY0|high|30|10|1|1|0|30:1:0:12
""", False, False),


("269062003","4/18/26","ASCEND","40v40","""
#GQJUGLQRQ|stage6yo|1|16|2|6|6|1:3:3:17,2:3:3:16
#Y0UUGPRRU|Americanpatriot|2|15|2|5|5|4:2:2:16,3:3:3:18
#P8QVULP2R|Dragon|3|14|0|0|0|
#209J8J0RL|Big Steppa|4|14|2|4|3|5:2:2:15,6:2:1:15
#GRGGPPQ8J|Pam from HR|5|13|2|6|3|16:3:2:13,11:3:1:13
#GRRYCUJP8|crimpo|6|13|2|6|4|8:3:1:13,10:3:3:13
#8J2V8998|DE1|7|13|1|3|3|7:3:3:16
#QP0CU0UC8|stage5yo|8|13|2|4|2|25:3:1:12,6:1:1:15
#2YV2YUQ2U|Jaedine|9|13|1|3|3|9:3:3:13
#LCUG8PUYC|Blue NINJA|10|13|2|6|2|13:3:1:13,14:3:1:13
#GJLRURGC2|Cole|11|13|1|3|1|20:3:1:13
#P9JPJ80CG|Aye|12|13|2|5|5|12:3:3:13,8:2:2:13
#QLPQC0GQ0|Loading…|13|13|2|4|4|13:2:2:13,11:2:2:13
#PGLV2YQC|Kizaru|14|13|1|2|2|14:2:2:13
#Q2RR2UV0U|Lowkey09|15|13|0|0|0|
#QYQU2JYYC|MR. ASURAN YT|16|13|2|6|6|17:3:3:13,18:3:3:13
#GLQQJ9UL2|⚡ Fernando⚡|17|13|0|0|0|
#8L9J0R2QJ|SWAGMUFFIN90|18|13|0|0|0|
#GV80Y9L0Y|studkiller|19|13|2|6|6|19:3:3:13,15:3:3:13
#PRCQVCCV2|Brandon|20|13|1|1|1|16:1:1:13
#Q89882QL9|fortnite_justin|21|13|0|0|0|
#CYPJGVRG|BlurTrigr|22|13|0|0|0|
#QY2RUL9LP|Lord-Aizen|23|13|2|6|6|23:3:3:12,22:3:3:12
#QLLPQV8VJ|uhlisuh|24|13|2|5|3|24:3:3:12,29:2:0:12
#R00L0CY9C|MiniPekka|25|12|2|5|5|21:3:3:12,20:2:2:13
#YVCJC0VCQ|Marrow|26|12|2|6|6|37:3:3:13,34:3:3:12
#QUJLUR02G|UNSTOPPABLE ADI|27|12|2|6|6|27:3:3:12,26:3:3:12
#R02R82YG9|DandyPickle|28|12|2|5|5|28:3:3:12,25:2:2:12
#R0RV2P0U0|Pharah|29|12|2|5|5|29:2:2:12,30:3:3:12
#QGRPYC928|⚡️LSWreckless⚡️|30|12|2|6|4|29:3:1:12,33:3:3:13
#QRGG8UCCP|Hey|31|12|2|6|4|32:3:3:12,36:3:1:12
#R22Q89CCU|Stevie Wonder|32|12|0|0|0|
#QP08RGVPQ|MACK|33|12|2|6|6|39:3:3:12,38:3:3:12
#9LL9VRPJ2|pickledpigeon23|34|12|1|2|2|36:2:2:12
#YRJCLPRG|s.inman|35|12|2|6|6|35:3:3:12,31:3:3:12
#Q8QQ8RJP9|tyraniann|36|12|1|2|0|40:2:0:11
#R2GPPJ220|das|37|11|1|2|0|40:2:0:11
#QUQ0RUG29|rinz|38|11|2|3|2|7:1:0:16,40:2:2:11
#98VGCVCCC|Tretor|39|11|0|0|0|
#QJL9ULYY0|high|40|10|1|0|0|40:0:0:11
""", False, False),


("268804808","4/16/26","SUPREMACÍA","30v30","""
#GQJUGLQRQ|stage6yo|1|16|2|6|6|2:3:3:15,1:3:3:16
#Y0UUGPRRU|Americanpatriot|2|15|0|0|0|
#209J8J0RL|Big Steppa|3|14|2|5|5|3:2:2:14,5:3:3:15
#GRGGPPQ8J|Pam from HR|4|13|2|5|3|4:3:3:14,3:2:0:14
#GRRYCUJP8|crimpo|5|13|2|6|6|7:3:3:14,6:3:3:14
#8J2V8998|DE1|6|13|2|3|0|3:1:0:14,1:2:0:16
#QP0CU0UC8|stage5yo|7|13|2|6|5|11:3:3:13,23:3:2:12
#LCUG8PUYC|Blue NINJA|8|13|0|0|0|
#GJLRURGC2|Cole|9|13|0|0|0|
#P9JPJ80CG|Aye|10|13|2|6|3|15:3:2:13,19:3:1:12
#QLPQC0GQ0|Loading…|11|13|2|5|5|10:3:3:13,8:2:2:13
#PGLV2YQC|Kizaru|12|13|2|6|3|12:3:3:14,25:3:0:12
#Q2RR2UV0U|Lowkey09|13|13|0|0|0|
#QYQU2JYYC|MR. ASURAN YT|14|13|2|4|4|14:3:3:13,15:1:1:13
#GV80Y9L0Y|studkiller|15|13|2|6|6|13:3:3:13,9:3:3:13
#PRCQVCCV2|Brandon|16|13|2|4|3|16:3:3:13,3:1:0:14
#GJ20RJ8RP|arius67'|17|13|2|6|4|17:3:3:13,8:3:1:13
#CYPJGVRG|BlurTrigr|18|13|2|4|3|18:3:3:12,3:1:0:14
#R00L0CY9C|MiniPekka|19|12|2|5|0|3:2:0:14,19:3:0:12
#R0RV2P0U0|Pharah|20|12|2|4|4|20:1:1:12,21:3:3:12
#QGRPYC928|⚡️LSWreckless⚡️|21|12|2|5|4|19:2:2:12,20:3:2:12
#QRGG8UCCP|Hey|22|12|0|0|0|
#8J2CQG9|Party|23|12|2|4|4|23:1:1:12,25:3:3:12
#R22Q89CCU|Stevie Wonder|24|12|2|6|4|24:3:1:12,22:3:3:12
#9LL9VRPJ2|pickledpigeon23|25|12|0|0|0|
#QP08RGVPQ|MACK|26|12|2|6|6|26:3:3:11,28:3:3:11
#YRJCLPRG|s.inman|27|12|2|5|5|24:2:2:12,27:3:3:11
#Q8QQ8RJP9|tyraniann|28|12|0|0|0|
#R2GPPJ220|das|29|11|2|5|0|19:2:0:12,25:3:0:12
#QUQ0RUG29|rinz|30|11|2|6|6|30:3:3:9,29:3:3:10
""", False, False),


("268539352","4/14/26","ENDZONE","35v35","""
#GQJUGLQRQ|stage6yo|1|16|2|6|6|1:3:3:15,2:3:3:16
#Y0UUGPRRU|Americanpatriot|2|15|2|5|0|2:3:0:16,1:2:0:15
#209J8J0RL|Big Steppa|3|14|2|5|5|3:3:3:16,5:2:2:15
#GRGGPPQ8J|Pam from HR|4|13|1|3|3|4:3:3:15
#GRRYCUJP8|crimpo|5|13|2|6|6|7:3:3:14,6:3:3:14
#QP0CU0UC8|stage5yo|6|13|2|6|2|8:3:1:13,17:3:1:13
#8J2V8998|DE1|7|13|2|3|0|15:1:0:13,5:2:0:15
#LCUG8PUYC|Blue NINJA|8|13|2|6|2|15:3:1:13,5:3:1:15
#GJLRURGC2|Cole|9|13|2|6|6|10:3:3:13,9:3:3:14
#P9JPJ80CG|Aye|10|13|2|5|3|12:3:1:13,8:2:2:13
#PGLV2YQC|Kizaru|11|13|2|6|3|11:3:3:15,35:3:0:8
#Q2RR2UV0U|Lowkey09|12|13|2|3|3|12:2:2:13,22:1:1:13
#QYQU2JYYC|MR. ASURAN YT|13|13|2|4|0|15:2:0:13,5:2:0:15
#8L9J0R2QJ|SWAGMUFFIN90|14|13|0|0|0|
#PRCQVCCV2|Brandon|15|13|2|3|2|15:1:1:13,17:2:1:13
#GJ20RJ8RP|arius67'|16|13|2|6|6|14:3:3:13,13:3:3:13
#CYPJGVRG|BlurTrigr|17|13|2|2|0|15:1:0:13,5:1:0:15
#GV80Y9L0Y|studkiller|18|13|2|6|6|18:3:3:13,20:3:3:13
#QQCRURLLQ|isaiah|19|12|0|0|0|
#R00L0CY9C|MiniPekka|20|12|2|6|5|19:3:3:13,22:3:2:13
#R02R82YG9|DandyPickle|21|12|2|4|2|21:2:2:13,19:2:0:13
#GU9CYCC8U|krump|22|12|2|3|1|17:1:0:13,15:2:1:13
#QGRPYC928|⚡️LSWreckless⚡️|23|12|2|6|4|23:3:3:12,21:3:1:13
#QRGG8UCCP|Hey|24|12|1|2|2|24:2:2:12
#R0RV2P0U0|Pharah|25|12|2|6|4|25:3:3:13,24:3:1:12
#PQ98J82PR|F16|26|12|2|4|4|16:3:3:13,17:1:1:13
#R22Q89CCU|Stevie Wonder|27|12|2|6|6|26:3:3:13,30:3:3:11
#L8PY0L99|dexd|28|12|0|0|0|
#QP08RGVPQ|MACK|29|12|2|6|6|29:3:3:12,27:3:3:12
#YRJCLPRG|s.inman|30|12|2|6|6|28:3:3:12,31:3:3:11
#QJJYY2PY9|Jihyo|31|12|1|1|0|15:1:0:13
#Q8QQ8RJP9|tyraniann|32|12|0|0|0|
#R2GPPJ220|das|33|11|2|6|6|33:3:3:11,32:3:3:12
#QUQ0RUG29|rinz|34|11|1|3|3|34:3:3:11
#QJL9ULYY0|high|35|10|1|3|3|35:3:3:8
""", False, False),


("268235660","4/11/26","The Nephalem","35v35","""
#GQJUGLQRQ|stage6yo|1|15|2|5|5|2:3:3:17,1:2:2:17
#Y0UUGPRRU|Americanpatriot|2|15|1|3|3|7:3:3:13
#209J8J0RL|Big Steppa|3|14|1|3|3|3:3:3:14
#GRGGPPQ8J|Pam from HR|4|13|2|6|6|4:3:3:16,6:3:3:14
#QP0CU0UC8|stage5yo|5|13|2|6|4|5:3:3:16,19:3:1:12
#8J2V8998|DE1|6|13|2|6|2|13:3:1:12,18:3:1:12
#LCUG8PUYC|Blue NINJA|7|13|2|1|0|1:0:0:17,7:1:0:13
#P9JPJ80CG|Aye|8|13|2|5|0|5:2:0:16,10:3:0:12
#Q2RR2UV0U|Lowkey09|9|13|2|5|5|9:2:2:13,8:3:3:13
#QYQU2JYYC|MR. ASURAN YT|10|13|2|4|0|6:1:0:14,5:3:0:16
#8L9J0R2QJ|SWAGMUFFIN90|11|13|0|0|0|
#PRCQVCCV2|Brandon|12|13|2|5|5|13:2:2:12,15:3:3:12
#CYPJGVRG|BlurTrigr|13|13|2|4|0|5:3:0:16,4:1:0:16
#GV80Y9L0Y|studkiller|14|12|2|6|6|14:3:3:12,12:3:3:13
#QQCRURLLQ|isaiah|15|12|0|0|0|
#R00L0CY9C|MiniPekka|16|12|2|6|6|16:3:3:12,11:3:3:12
#YVCJC0VCQ|Marrow|17|12|2|5|5|17:3:3:13,18:2:2:12
#GLR9PCLCJ|Jack|18|12|0|0|0|
#GU9CYCC8U|krump|19|12|2|5|5|19:2:2:12,10:3:3:12
#QGRPYC928|⚡️LSWreckless⚡️|20|12|2|6|4|20:3:3:12,9:3:1:13
#QRGG8UCCP|Hey|21|12|1|3|3|24:3:3:12
#PQ98J82PR|F16|22|12|2|5|5|25:3:3:12,21:2:2:12
#R0RV2P0U0|Pharah|23|12|2|6|6|23:3:3:12,22:3:3:12
#L8PY0L99|dexd|24|12|0|0|0|
#8J2CQG9|Party|25|12|2|6|2|21:3:1:12,29:3:1:11
#9LL9VRPJ2|pickledpigeon23|26|12|2|5|5|35:3:3:9,30:2:2:11
#R22Q89CCU|Stevie Wonder|27|12|2|6|4|28:3:3:11,30:3:1:11
#QP08RGVPQ|MACK|28|12|2|6|6|27:3:3:12,26:3:3:12
#QJJYY2PY9|Jihyo|29|12|1|2|2|29:2:2:11
#Q8QQ8RJP9|tyraniann|30|12|0|0|0|
#R2GPPJ220|das|31|11|2|6|6|31:3:3:11,32:3:3:10
#98VGCVCCC|Tretor|32|11|0|0|0|
#QUQ0RUG29|rinz|33|11|1|3|3|33:3:3:10
#QJL9ULYY0|high|34|10|1|3|3|34:3:3:10
#GUYQCJCQL|icyace|35|10|0|0|0|
""", False, False),


("8LGRLVYU9","4/9/26","Exspan","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|3|3|1:3:3:14
#LC020U2Q|drybonez|2|15|1|2|2|2:2:2:13
#Y0UUGPRRU|Americanpatriot|3|15|1|3|3|3:3:3:13
#P8QVULP2R|Dragon|4|14|1|3|3|4:3:3:13
#GRGGPPQ8J|Pam from HR|5|13|1|3|3|5:3:3:12
#QP0CU0UC8|stage5yo|6|13|1|3|3|6:3:3:12
#8J2V8998|DE1|7|13|1|3|3|7:3:3:11
#GJLRURGC2|Cole|8|13|1|3|3|8:3:3:11
#P9JPJ80CG|Aye|9|13|1|3|3|9:3:3:11
#PGLV2YQC|Kizaru|10|13|1|3|3|10:3:3:10
#QYQU2JYYC|MR. ASURAN YT|11|13|1|3|3|11:3:3:10
#8L9J0R2QJ|SWAGMUFFIN90|12|13|1|3|3|12:3:3:10
#PRCQVCCV2|Brandon|13|13|1|3|3|13:3:3:9
#GJ20RJ8RP|arius67'|14|13|1|3|3|14:3:3:9
#QUJLUR02G|UNSTOPPABLE ADI|15|12|1|3|0|17:3:0:9
#YVCJC0VCQ|Marrow|16|12|1|3|3|16:3:3:9
#GLR9PCLCJ|Jack|17|12|1|3|3|17:3:3:9
#R02R82YG9|DandyPickle|18|12|1|3|3|18:3:3:9
#QLLPQV8VJ|uhlisuh|19|12|1|3|3|19:3:3:9
#QRGG8UCCP|Hey|20|12|1|3|3|20:3:3:9
#R0RV2P0U0|Pharah|21|12|1|3|3|21:3:3:9
#9LL9VRPJ2|pickledpigeon23|22|12|1|3|3|22:3:3:9
#QP08RGVPQ|MACK|23|12|1|3|3|23:3:3:9
#R22Q89CCU|Stevie Wonder|24|12|1|3|3|24:3:3:10
#Q8QQ8RJP9|tyraniann|25|11|1|3|3|25:3:3:9
#R2GPPJ220|das|26|11|1|3|3|26:3:3:9
#98VGCVCCC|Tretor|27|11|1|3|3|27:3:3:9
#QUQ0RUG29|rinz|28|11|1|3|3|28:3:3:9
#QJL9ULYY0|high|29|10|1|3|3|29:3:3:8
#GUYQCJCQL|icyace|30|10|1|3|3|30:3:3:7
""", False, True),


("8LGQYCQQ2","4/8/26","الرعب","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|3|3|1:3:3:15
#LC020U2Q|drybonez|2|15|1|3|3|2:3:3:14
#Y0UUGPRRU|Americanpatriot|3|15|1|3|3|3:3:3:13
#P8QVULP2R|Dragon|4|14|1|3|3|4:3:3:13
#GRGGPPQ8J|Pam from HR|5|13|1|3|3|14:3:3:8
#QP0CU0UC8|stage5yo|6|13|1|3|3|6:3:3:14
#8J2V8998|DE1|7|13|1|3|3|7:3:3:11
#GJLRURGC2|Cole|8|13|1|3|3|9:3:3:9
#P9JPJ80CG|Aye|9|13|1|3|3|12:3:3:9
#PGLV2YQC|Kizaru|10|13|1|3|3|10:3:3:9
#QYQU2JYYC|MR. ASURAN YT|11|13|1|3|3|11:3:3:9
#8L9J0R2QJ|SWAGMUFFIN90|12|13|1|3|3|24:3:3:8
#PRCQVCCV2|Brandon|13|13|1|3|3|13:3:3:9
#GJ20RJ8RP|arius67'|14|13|1|3|3|5:3:3:13
#QUJLUR02G|UNSTOPPABLE ADI|15|12|1|3|3|15:3:3:8
#YVCJC0VCQ|Marrow|16|12|1|3|3|16:3:3:8
#GLR9PCLCJ|Jack|17|12|1|3|3|17:3:3:8
#R02R82YG9|DandyPickle|18|12|1|3|3|18:3:3:8
#QLLPQV8VJ|uhlisuh|19|12|1|3|3|19:3:3:8
#QRGG8UCCP|Hey|20|12|1|3|3|20:3:3:8
#9LL9VRPJ2|pickledpigeon23|21|12|1|3|3|21:3:3:8
#QP08RGVPQ|MACK|22|12|1|3|3|22:3:3:8
#R22Q89CCU|Stevie Wonder|23|12|1|3|3|23:3:3:8
#GUC8Q08UU|Sen|24|12|1|3|3|8:3:3:9
#Q8QQ8RJP9|tyraniann|25|11|0|0|0|
#R2GPPJ220|das|26|11|1|3|3|26:3:3:8
#98VGCVCCC|Tretor|27|11|1|3|3|27:3:3:8
#QUQ0RUG29|rinz|28|11|1|0|0|28:0:0:7
#QJL9ULYY0|high|29|10|1|3|3|29:3:3:8
#GUYQCJCQL|icyace|30|10|1|3|3|30:3:3:7
""", False, True),


("8LGY9RLGQ","4/7/26","123","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|3|3|6:3:3:14
#LC020U2Q|drybonez|2|15|1|3|3|2:3:3:15
#Y0UUGPRRU|Americanpatriot|3|15|1|3|3|3:3:3:14
#P8QVULP2R|Dragon|4|14|1|3|3|4:3:3:14
#GRGGPPQ8J|Pam from HR|5|13|1|3|3|5:3:3:14
#QP0CU0UC8|stage5yo|6|13|1|3|3|7:3:3:13
#8J2V8998|DE1|7|13|1|3|3|19:3:3:12
#GJLRURGC2|Cole|8|13|1|2|2|8:2:2:13
#P9JPJ80CG|Aye|9|13|1|2|2|9:2:2:13
#QLPQC0GQ0|Loading…|10|13|1|3|3|10:3:3:13
#PGLV2YQC|Kizaru|11|13|1|2|2|11:2:2:13
#QYQU2JYYC|MR. ASURAN YT|12|13|1|3|3|12:3:3:13
#8L9J0R2QJ|SWAGMUFFIN90|13|13|0|0|0|
#PRCQVCCV2|Brandon|14|13|1|3|3|14:3:3:15
#GJ20RJ8RP|arius67'|15|13|1|3|3|15:3:3:13
#CYPJGVRG|BlurTrigr|16|13|1|3|3|16:3:3:14
#QQCRURLLQ|isaiah|17|12|0|0|0|
#GV80Y9L0Y|studkiller|18|12|1|2|2|18:2:2:12
#QUJLUR02G|UNSTOPPABLE ADI|19|12|1|0|0|19:0:0:12
#R02R82YG9|DandyPickle|20|12|1|2|2|20:2:2:12
#GLR9PCLCJ|Jack|21|12|1|2|2|21:2:2:12
#YVCJC0VCQ|Marrow|22|12|1|3|3|22:3:3:12
#QLLPQV8VJ|uhlisuh|23|12|1|2|2|23:2:2:12
#R00L0CY9C|MiniPekka|24|12|1|3|3|24:3:3:12
#GU9CYCC8U|krump|25|12|1|3|3|25:3:3:12
#QGRPYC928|⚡️LSWreckless⚡️|26|12|1|3|3|26:3:3:12
#R0RV2P0U0|Pharah|27|12|1|3|3|27:3:3:13
#9LL9VRPJ2|pickledpigeon23|28|12|1|3|3|28:3:3:12
#8J2CQG9|Party|29|12|1|3|3|29:3:3:13
#R22Q89CCU|Stevie Wonder|30|12|1|3|3|30:3:3:12
""", False, True),


("8LG98L2PC","4/6/26","Mndo Kediri","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|3|3|1:3:3:17
#LC020U2Q|drybonez|2|15|1|1|1|2:1:1:16
#Y0UUGPRRU|Americanpatriot|3|15|1|3|2|7:3:2:13
#P8QVULP2R|Dragon|4|14|1|3|2|12:3:2:12
#GRGGPPQ8J|Pam from HR|5|13|1|2|2|5:2:2:14
#8J2V8998|DE1|6|13|1|3|3|6:3:3:13
#GJLRURGC2|Cole|7|13|1|1|1|7:1:1:13
#P9JPJ80CG|Aye|8|13|1|3|3|8:3:3:13
#QLPQC0GQ0|Loading…|9|13|1|3|3|9:3:3:13
#PGLV2YQC|Kizaru|10|13|1|3|3|11:3:3:12
#GJ20RJ8RP|arius67'|11|13|1|3|3|10:3:3:12
#PRCQVCCV2|Brandon|12|13|1|1|1|12:1:1:12
#CYPJGVRG|BlurTrigr|13|13|1|3|3|13:3:3:12
#QQCRURLLQ|isaiah|14|12|1|3|3|14:3:3:12
#GV80Y9L0Y|studkiller|15|12|1|3|3|15:3:3:12
#QUJLUR02G|UNSTOPPABLE ADI|16|12|1|3|3|16:3:3:12
#R02R82YG9|DandyPickle|17|12|1|3|3|17:3:3:12
#GLR9PCLCJ|Jack|18|12|1|3|3|18:3:3:12
#YVCJC0VCQ|Marrow|19|12|1|3|3|19:3:3:12
#QLLPQV8VJ|uhlisuh|20|12|1|3|3|20:3:3:12
#R00L0CY9C|MiniPekka|21|12|1|3|3|21:3:3:12
#GU9CYCC8U|krump|22|12|1|3|3|22:3:3:12
#QGRPYC928|⚡️LSWreckless⚡️|23|12|1|3|3|23:3:3:11
#R0RV2P0U0|Pharah|24|12|1|3|3|24:3:3:11
#9LL9VRPJ2|pickledpigeon23|25|12|1|3|3|25:3:3:11
#R22Q89CCU|Stevie Wonder|26|12|1|3|3|26:3:3:11
#8J2CQG9|Party|27|12|1|3|3|27:3:3:11
#QP08RGVPQ|MACK|28|12|1|3|3|28:3:3:10
#QUQ0RUG29|rinz|29|11|1|3|3|29:3:3:10
#QJL9ULYY0|high|30|10|1|3|3|30:3:3:10
""", False, True),


("8LG0VRGUQ","4/5/26","Excessive Force","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|3|3|1:3:3:18
#LC020U2Q|drybonez|2|15|1|2|2|2:2:2:15
#Y0UUGPRRU|Americanpatriot|3|15|1|3|3|3:3:3:14
#P8QVULP2R|Dragon|4|14|1|3|3|4:3:3:14
#GRGGPPQ8J|Pam from HR|5|13|1|3|3|5:3:3:13
#8J2V8998|DE1|6|13|1|3|3|6:3:3:13
#LCUG8PUYC|Blue NINJA|7|13|0|0|0|
#GJLRURGC2|Cole|8|13|1|2|2|8:2:2:13
#P9JPJ80CG|Aye|9|13|1|2|2|9:2:2:13
#QLPQC0GQ0|Loading…|10|13|1|2|2|10:2:2:13
#PGLV2YQC|Kizaru|11|13|1|3|3|11:3:3:13
#8L9J0R2QJ|SWAGMUFFIN90|12|13|1|3|3|12:3:3:13
#GJ20RJ8RP|arius67'|13|13|1|3|3|13:3:3:13
#CYPJGVRG|BlurTrigr|14|13|1|3|3|14:3:3:13
#QQCRURLLQ|isaiah|15|12|1|3|3|15:3:3:13
#GV80Y9L0Y|studkiller|16|12|1|3|3|16:3:3:12
#PRCQVCCV2|Brandon|17|13|1|3|3|17:3:3:12
#QUJLUR02G|UNSTOPPABLE ADI|18|12|1|1|1|18:1:1:12
#GLR9PCLCJ|Jack|19|12|1|3|3|19:3:3:13
#YVCJC0VCQ|Marrow|20|12|1|2|2|20:2:2:12
#QLLPQV8VJ|uhlisuh|21|12|1|2|2|21:2:2:12
#R00L0CY9C|MiniPekka|22|12|1|3|3|22:3:3:12
#GU9CYCC8U|krump|23|12|1|3|3|23:3:3:12
#QGRPYC928|⚡️LSWreckless⚡️|24|12|1|3|3|24:3:3:12
#R0RV2P0U0|Pharah|25|12|1|3|3|25:3:3:12
#9LL9VRPJ2|pickledpigeon23|26|12|1|1|1|26:1:1:12
#R22Q89CCU|Stevie Wonder|27|12|1|3|3|27:3:3:12
#QP08RGVPQ|MACK|28|12|1|3|3|28:3:3:12
#8J2CQG9|Party|29|12|1|3|3|29:3:3:10
#QUQ0RUG29|rinz|30|11|1|3|3|30:3:3:10
""", False, True),


("8LQUVPLJ9","4/4/26","ملوك كلاش","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|3|3|1:3:3:14
#LC020U2Q|drybonez|2|15|1|3|3|2:3:3:14
#Y0UUGPRRU|Americanpatriot|3|15|1|3|3|3:3:3:13
#P8QVULP2R|Dragon|4|14|1|3|3|4:3:3:13
#GRGGPPQ8J|Pam from HR|5|13|1|3|3|27:3:3:10
#8J2V8998|DE1|6|13|1|3|3|6:3:3:12
#LCUG8PUYC|Blue NINJA|7|13|1|3|3|7:3:3:11
#P9JPJ80CG|Aye|8|13|1|3|3|8:3:3:11
#QLPQC0GQ0|Loading…|9|13|1|3|3|9:3:3:11
#PGLV2YQC|Kizaru|10|13|1|3|3|10:3:3:11
#GJ20RJ8RP|arius67'|11|13|1|3|3|11:3:3:11
#QQCRURLLQ|isaiah|12|12|1|3|3|12:3:3:10
#GV80Y9L0Y|studkiller|13|12|1|3|3|13:3:3:10
#PRCQVCCV2|Brandon|14|12|1|3|3|14:3:3:10
#QUJLUR02G|UNSTOPPABLE ADI|15|12|1|3|3|15:3:3:10
#8JYR0RRJU|$$BLAZE KING$$|16|12|0|0|0|
#R02R82YG9|DandyPickle|17|12|1|3|3|17:3:3:10
#QLLPQV8VJ|uhlisuh|18|12|1|3|3|18:3:3:10
#QCGPVQ999|cypher|19|12|1|3|3|19:3:3:10
#R00L0CY9C|MiniPekka|20|12|1|3|3|20:3:3:10
#GU9CYCC8U|krump|21|12|1|3|3|21:3:3:10
#QGRPYC928|⚡️LSWreckless⚡️|22|12|1|3|3|22:3:3:10
#L8PY0L99|dexd|23|12|0|0|0|
#R0RV2P0U0|Pharah|24|12|1|3|3|24:3:3:10
#9LL9VRPJ2|pickledpigeon23|25|12|1|3|3|25:3:3:10
#8J2CQG9|Party|26|12|1|3|3|26:3:3:10
#GUC8Q08UU|Sen|27|12|1|2|2|5:2:2:12
#YRJCLPRG|s.inman|28|11|1|3|3|28:3:3:10
#QUQ0RUG29|rinz|29|11|1|3|3|29:3:3:10
#QJL9ULYY0|high|30|10|1|3|3|30:3:3:9
""", False, True),


("8LQCG02G9","4/3/26","indian army new","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|2|2|1:2:2:16
#LC020U2Q|drybonez|2|15|1|2|2|2:2:2:15
#Y0UUGPRRU|Americanpatriot|3|15|1|1|1|3:1:1:15
#P8QVULP2R|Dragon|4|14|1|2|2|4:2:2:15
#GRGGPPQ8J|Pam from HR|5|13|1|2|2|5:2:2:16
#QP0CU0UC8|stage5yo|6|13|1|2|2|6:2:2:16
#8J2V8998|DE1|7|13|1|2|2|7:2:2:14
#LCUG8PUYC|Blue NINJA|8|13|1|1|1|8:1:1:14
#GJLRURGC2|Cole|9|13|1|1|1|9:1:1:14
#P9JPJ80CG|Aye|10|13|1|2|2|10:2:2:14
#QLPQC0GQ0|Loading…|11|13|1|2|2|11:2:2:13
#PGLV2YQC|Kizaru|12|13|1|2|2|12:2:2:13
#QYQU2JYYC|MR. ASURAN YT|13|13|1|2|2|13:2:2:13
#8L9J0R2QJ|SWAGMUFFIN90|14|13|1|3|3|27:3:3:11
#GJ20RJ8RP|arius67'|15|13|1|3|3|15:3:3:13
#QQCRURLLQ|isaiah|16|12|1|3|3|16:3:3:13
#CYPJGVRG|BlurTrigr|17|13|1|2|2|17:2:2:13
#GV80Y9L0Y|studkiller|18|12|1|3|3|18:3:3:13
#QUJLUR02G|UNSTOPPABLE ADI|19|12|1|1|1|19:1:1:13
#R02R82YG9|DandyPickle|20|12|1|3|3|20:3:3:13
#GLR9PCLCJ|Jack|21|12|1|2|2|21:2:2:13
#YVCJC0VCQ|Marrow|22|12|1|2|2|22:2:2:12
#R00L0CY9C|MiniPekka|23|12|1|2|2|23:2:2:12
#QLLPQV8VJ|uhlisuh|24|12|1|3|3|24:3:3:13
#GU9CYCC8U|krump|25|12|1|3|3|25:3:3:11
#QGRPYC928|⚡️LSWreckless⚡️|26|12|1|3|3|26:3:3:11
#Q9J8YYYCJ|CLASHER ADITYA|27|12|0|0|0|
#R0RV2P0U0|Pharah|28|12|1|3|3|28:3:3:10
#R22Q89CCU|Stevie Wonder|29|12|1|3|3|29:3:3:10
#8J2CQG9|Party|30|12|1|3|3|30:3:3:9
""", False, True),


("267804602","4/1/26","MABAR VIP","40v40","""
#GQJUGLQRQ|stage6yo|1|15|2|6|6|1:3:3:17,2:3:3:16
#LC020U2Q|drybonez|2|15|2|6|6|3:3:3:14,4:3:3:14
#Y0UUGPRRU|Americanpatriot|3|15|2|6|4|5:3:1:13,6:3:3:13
#P8QVULP2R|Dragon|4|14|2|6|3|22:3:1:12,27:3:2:12
#GRGGPPQ8J|Pam from HR|5|13|2|6|4|7:3:3:13,8:3:1:13
#QP0CU0UC8|stage5yo|6|13|2|5|0|6:3:0:13,1:2:0:17
#8J2V8998|DE1|7|13|2|4|0|1:2:0:17,2:2:0:16
#LCUG8PUYC|Blue NINJA|8|13|2|6|6|9:3:3:13,10:3:3:13
#GJLRURGC2|Cole|9|13|2|5|2|8:2:2:13,4:3:0:14
#P9JPJ80CG|Aye|10|13|2|6|3|12:3:1:13,29:3:2:12
#PGLV2YQC|Kizaru|11|13|2|5|3|11:3:2:13,12:2:1:13
#QYQU2JYYC|MR. ASURAN YT|12|13|2|6|3|15:3:2:12,17:3:1:12
#8L9J0R2QJ|SWAGMUFFIN90|13|13|2|5|0|14:3:0:12,9:2:0:13
#QLPQC0GQ0|Loading…|14|13|2|4|4|13:3:3:13,12:1:1:13
#CYPJGVRG|BlurTrigr|15|12|2|4|4|15:1:1:12,14:3:3:12
#GV80Y9L0Y|studkiller|16|12|2|4|4|16:3:3:12,11:1:1:13
#PRCQVCCV2|Brandon|17|12|2|3|2|17:2:2:12,15:1:0:12
#QUJLUR02G|UNSTOPPABLE ADI|18|12|2|6|6|19:3:3:12,18:3:3:12
#GJ20RJ8RP|arius67'|19|12|2|5|4|5:2:2:13,30:3:2:12
#R02R82YG9|DandyPickle|20|12|2|5|0|20:2:0:12,19:3:0:12
#8JYR0RRJU|$$BLAZE KING$$|21|12|0|0|0|
#QLVYPL2L0|EMAN|22|12|0|0|0|
#YVCJC0VCQ|Marrow|23|12|2|6|6|23:3:3:12,21:3:3:12
#R00L0CY9C|MiniPekka|24|12|2|5|5|24:3:3:12,22:2:2:12
#GU9CYCC8U|krump|25|12|2|6|6|25:3:3:12,20:3:3:12
#QLLPQV8VJ|uhlisuh|26|12|2|6|5|26:3:3:12,36:3:2:11
#L8PY0L99|dexd|27|12|1|3|1|33:3:1:11
#Q9J8YYYCJ|CLASHER ADITYA|28|12|0|0|0|
#QRGG8UCCP|Hey|29|12|1|3|3|32:3:3:11
#9LL9VRPJ2|pickledpigeon23|30|12|2|2|2|30:1:1:12,29:1:1:12
#R0RV2P0U0|Pharah|31|12|2|6|1|38:3:1:11,40:3:0:10
#R22Q89CCU|Stevie Wonder|32|12|1|3|0|40:3:0:10
#QP08RGVPQ|MACK|33|12|2|5|5|31:3:3:11,33:2:2:11
#GUC8Q08UU|Sen|34|12|2|4|4|28:3:3:12,27:1:1:12
#YRJCLPRG|s.inman|35|11|2|4|4|36:1:1:11,37:3:3:11
#Q8QQ8RJP9|tyraniann|36|11|0|0|0|
#R2GPPJ220|das|37|11|2|6|6|35:3:3:11,34:3:3:11
#98VGCVCCC|Tretor|38|11|1|1|0|2:1:0:16
#QUQ0RUG29|rinz|39|11|2|5|5|39:3:3:10,38:2:2:11
#QJL9ULYY0|high|40|10|1|3|3|40:3:3:10
""", False, False),


("267573823","3/30/26","Infiniti Power","40v40","""
#GQJUGLQRQ|stage6yo|1|15|2|4|4|1:1:1:18,2:3:3:17
#Y0UUGPRRU|Americanpatriot|2|15|2|2|0|1:1:0:18,3:1:0:16
#LC020U2Q|drybonez|3|15|2|5|5|4:2:2:14,6:3:3:13
#P8QVULP2R|Dragon|4|14|2|6|4|4:3:1:14,5:3:3:14
#GRGGPPQ8J|Pam from HR|5|13|2|5|2|17:3:1:12,3:2:1:16
#QP0CU0UC8|stage5yo|6|13|2|6|6|7:3:3:13,9:3:3:15
#8J2V8998|DE1|7|13|2|4|0|5:2:0:14,4:2:0:14
#LCUG8PUYC|Blue NINJA|8|13|2|6|6|14:3:3:12,12:3:3:12
#GJLRURGC2|Cole|9|13|1|0|0|3:0:0:16
#P9JPJ80CG|Aye|10|13|2|4|0|10:3:0:14,13:1:0:12
#PGLV2YQC|Kizaru|11|13|2|6|4|11:3:3:13,15:3:1:12
#QYQU2JYYC|MR. ASURAN YT|12|13|2|6|4|21:3:1:12,27:3:3:12
#QLPQC0GQ0|Loading…|13|13|2|6|6|10:3:3:14,16:3:3:12
#QQCRURLLQ|isaiah|14|12|0|0|0|
#CYPJGVRG|BlurTrigr|15|12|2|5|4|15:2:2:12,18:3:2:12
#GV80Y9L0Y|studkiller|16|12|2|6|4|31:3:1:12,40:3:3:10
#PRCQVCCV2|Brandon|17|12|2|2|2|17:1:1:12,18:1:1:12
#QUJLUR02G|UNSTOPPABLE ADI|18|12|2|6|6|19:3:3:12,13:3:3:12
#R02R82YG9|DandyPickle|19|12|1|3|0|19:3:0:12
#GJ20RJ8RP|arius67'|20|12|2|6|6|20:3:3:12,8:3:3:13
#8JYR0RRJU|$$BLAZE KING$$|21|12|2|5|5|21:2:2:12,22:3:3:12
#QLVYPL2L0|EMAN|22|12|2|6|6|33:3:3:12,34:3:3:12
#GLR9PCLCJ|Jack|23|12|0|0|0|
#YVCJC0VCQ|Marrow|24|12|2|6|6|24:3:3:12,23:3:3:12
#QLLPQV8VJ|uhlisuh|25|12|2|5|4|25:3:3:12,17:2:1:12
#R00L0CY9C|MiniPekka|26|12|2|6|6|28:3:3:12,30:3:3:12
#PQ98J82PR|F16|27|12|0|0|0|
#Q9J8YYYCJ|CLASHER ADITYA|28|12|0|0|0|
#QGRPYC928|⚡️LSWreckless⚡️|29|12|2|6|6|29:3:3:12,26:3:3:12
#QRGG8UCCP|Hey|30|12|1|1|1|32:1:1:12
#9LL9VRPJ2|pickledpigeon23|31|12|2|3|3|38:2:2:12,37:1:1:12
#R0RV2P0U0|Pharah|32|12|2|5|4|31:2:2:12,32:3:2:12
#Y0QUU29LY|Amir|33|12|0|0|0|
#R22Q89CCU|Stevie Wonder|34|12|2|4|1|3:1:1:16,40:3:0:10
#QP08RGVPQ|MACK|35|12|2|6|4|38:3:1:12,35:3:3:13
#GUC8Q08UU|Sen|36|12|1|3|3|39:3:3:11
#YRJCLPRG|s.inman|37|11|2|6|5|36:3:3:12,37:3:2:12
#R2GPPJ220|das|38|11|2|4|0|22:1:0:12,38:3:0:12
#98VGCVCCC|Tretor|39|11|0|0|0|
#QUQ0RUG29|rinz|40|11|1|3|0|40:3:0:10
""", False, False),
("267347499","3/28/26","Aliens Worriors","40v40","""
#GQJUGLQRQ|stage6yo|1|15|2|6|6|2:3:3:15,1:3:3:18
#Y0UUGPRRU|Americanpatriot|2|15|1|2|2|3:2:2:15
#LC020U2Q|drybonez|3|15|2|6|6|5:3:3:15,6:3:3:16
#P8QVULP2R|Dragon|4|14|2|6|6|7:3:3:14,4:3:3:15
#GRGGPPQ8J|Pam from HR|5|13|2|6|2|11:3:1:13,15:3:1:13
#QP0CU0UC8|stage5yo|6|13|2|6|5|10:3:3:13,14:3:2:13
#8J2V8998|DE1|7|13|2|5|3|13:3:3:13,3:2:0:15
#LCUG8PUYC|Blue NINJA|8|13|2|6|2|17:3:1:12,18:3:1:12
#GJLRURGC2|Cole|9|13|2|5|5|9:3:3:13,8:2:2:13
#P9JPJ80CG|Aye|10|13|2|4|0|11:2:0:13,10:2:0:13
#PGLV2YQC|Kizaru|11|13|2|5|3|11:2:2:13,24:3:1:12
#8L9J0R2QJ|SWAGMUFFIN90|12|13|0|0|0|
#QYQU2JYYC|MR. ASURAN YT|13|13|2|6|4|16:3:3:13,19:3:1:12
#QQCRURLLQ|isaiah|14|12|2|6|4|8:3:1:13,12:3:3:13
#CYPJGVRG|BlurTrigr|15|12|2|3|3|15:2:2:13,14:1:1:13
#GV80Y9L0Y|studkiller|16|12|2|6|2|28:3:1:12,29:3:1:12
#PRCQVCCV2|Brandon|17|12|2|4|3|17:2:2:12,19:2:1:12
#QUJLUR02G|UNSTOPPABLE ADI|18|12|2|5|5|18:2:2:12,20:3:3:12
#R02R82YG9|DandyPickle|19|12|2|4|4|19:1:1:12,22:3:3:13
#8JYR0RRJU|$$BLAZE KING$$|20|12|2|4|3|26:3:3:12,25:1:0:12
#YVCJC0VCQ|Marrow|21|12|2|6|6|21:3:3:12,23:3:3:12
#GLR9PCLCJ|Jack|22|12|0|0|0|
#R00L0CY9C|MiniPekka|23|12|2|5|2|24:2:0:12,25:3:2:12
#QLLPQV8VJ|uhlisuh|24|12|2|5|3|24:2:2:12,39:3:1:11
#PQ98J82PR|F16|25|12|0|0|0|
#Q9J8YYYCJ|CLASHER ADITYA|26|12|2|3|3|29:2:2:12,25:1:1:12
#QRGG8UCCP|Hey|27|12|1|3|3|33:3:3:12
#QGRPYC928|⚡️LSWreckless⚡️|28|12|2|5|5|28:2:2:12,27:3:3:12
#9LL9VRPJ2|pickledpigeon23|29|12|0|0|0|
#R0RV2P0U0|Pharah|30|12|2|6|6|30:3:3:12,31:3:3:12
#Y0QUU29LY|Amir|31|12|1|3|1|35:3:1:12
#R22Q89CCU|Stevie Wonder|32|12|2|6|5|32:3:3:12,34:3:2:12
#QP08RGVPQ|MACK|33|12|2|6|4|36:3:1:12,38:3:3:11
#R090CP8LJ|tj|34|12|0|0|0|
#Q8QQ8RJP9|tyraniann|35|11|0|0|0|
#YRJCLPRG|s.inman|36|11|2|3|0|29:1:0:12,28:2:0:12
#R2GPPJ220|das|37|11|2|5|5|37:3:3:12,36:2:2:12
#98VGCVCCC|Tretor|38|11|0|0|0|
#QUQ0RUG29|rinz|39|11|2|5|5|39:2:2:11,40:3:3:9
#QJL9ULYY0|high|40|10|2|3|3|35:2:2:12,34:1:1:12
""", False, False),

("267055821","3/25/26","gubug indah 03","35v35","""
#GQJUGLQRQ|stage6yo|1|15|2|6|5|1:3:3:15,24:3:2:12
#Y0UUGPRRU|Americanpatriot|2|15|2|6|4|2:3:3:14,18:3:1:12
#P8QVULP2R|Dragon|3|14|2|6|4|3:3:3:14,21:3:1:12
#GRGGPPQ8J|Pam from HR|4|13|2|6|2|4:3:1:13,7:3:1:13
#QP0CU0UC8|stage5yo|5|13|2|6|4|8:3:3:13,22:3:1:12
#8J2V8998|DE1|6|13|2|5|5|6:3:3:13,7:2:2:13
#LCUG8PUYC|Blue NINJA|7|13|2|5|3|11:3:3:13,2:2:0:14
#GJLRURGC2|Cole|8|13|2|6|6|5:3:3:13,10:3:3:13
#PGLV2YQC|Kizaru|9|13|2|6|6|9:3:3:13,30:3:3:13
#8L9J0R2QJ|SWAGMUFFIN90|10|13|2|6|2|26:3:1:12,31:3:1:12
#QYQU2JYYC|MR. ASURAN YT|11|13|2|3|0|1:1:0:15,2:2:0:14
#QQCRURLLQ|isaiah|12|12|2|5|5|12:3:3:13,4:2:2:13
#CYPJGVRG|BlurTrigr|13|12|2|6|5|13:3:3:13,17:3:2:12
#GV80Y9L0Y|studkiller|14|12|2|5|5|14:3:3:13,18:2:2:12
#R02R82YG9|DandyPickle|15|12|2|6|6|15:3:3:12,19:3:3:12
#QUJLUR02G|UNSTOPPABLE ADI|16|12|2|6|6|16:3:3:12,20:3:3:12
#PRCQVCCV2|Brandon|17|12|2|2|1|17:1:1:12,31:1:0:12
#QLVYPL2L0|EMAN|18|12|0|0|0|
#YVCJC0VCQ|Marrow|19|12|2|5|5|22:2:2:12,23:3:3:12
#GLR9PCLCJ|Jack|20|12|1|2|0|31:2:0:12
#QLLPQV8VJ|uhlisuh|21|12|2|4|3|21:2:2:12,31:2:1:12
#PQ98J82PR|F16|22|12|2|4|0|32:2:0:12,31:2:0:12
#L8PY0L99|dexd|23|12|0|0|0|
#Q9J8YYYCJ|CLASHER ADITYA|24|12|2|5|1|32:3:1:12,22:2:0:12
#9LL9VRPJ2|pickledpigeon23|25|12|2|2|2|33:1:1:12,31:1:1:12
#R00L0CY9C|MiniPekka|26|12|2|4|4|26:1:1:12,27:3:3:12
#R0RV2P0U0|Pharah|27|12|2|3|1|26:2:1:12,24:1:0:12
#QP08RGVPQ|MACK|28|12|2|6|3|34:3:1:11,33:3:2:12
#R22Q89CCU|Stevie Wonder|29|12|2|6|6|29:3:3:12,28:3:3:12
#GUC8Q08UU|Sen|30|12|0|0|0|
#Q8QQ8RJP9|tyraniann|31|11|1|1|0|32:1:0:12
#R2GPPJ220|das|32|11|2|5|5|32:2:2:12,25:3:3:12
#98VGCVCCC|Tretor|33|11|1|2|0|31:2:0:12
#QUQ0RUG29|rinz|34|11|2|2|1|32:1:0:12,24:1:1:12
#QJL9ULYY0|high|35|10|2|5|5|35:3:3:9,34:2:2:11
""", False, False),

("266778477","3/23/26","SCHIZO","35v35","""
#GQJUGLQRQ|stage6yo|1|15|2|6|6|2:3:3:16,1:3:3:18
#Y0UUGPRRU|Americanpatriot|2|15|0|0|0|
#GRGGPPQ8J|Pam from HR|3|13|2|6|4|3:3:3:13,13:3:1:12
#GJLRURGC2|Cole|4|13|2|5|0|4:3:0:13,2:2:0:16
#8J2V8998|DE1|5|13|2|6|6|7:3:3:13,4:3:3:13
#LCUG8PUYC|Blue NINJA|6|13|2|6|6|10:3:3:12,9:3:3:12
#QP0CU0UC8|stage5yo|7|13|2|6|0|9:3:0:12,17:3:0:12
#PGLV2YQC|Kizaru|8|13|2|6|4|6:3:3:13,14:3:1:12
#QYQU2JYYC|MR. ASURAN YT|9|13|2|1|0|3:1:0:13,1:0:0:18
#8L9J0R2QJ|SWAGMUFFIN90|10|13|2|4|0|9:3:0:12,7:1:0:13
#P9JPJ80CG|Aye|11|13|1|3|3|11:3:3:12
#QQCRURLLQ|isaiah|12|12|2|6|6|12:3:3:12,5:3:3:13
#CYPJGVRG|BlurTrigr|13|12|2|4|4|13:2:2:12,15:2:2:12
#LG0JP2C8U|George|14|12|2|4|3|14:2:2:12,23:2:1:12
#R02R82YG9|DandyPickle|15|12|2|4|3|20:1:1:12,24:3:2:12
#QUJLUR02G|UNSTOPPABLE ADI|16|12|2|6|6|16:3:3:12,17:3:3:12
#QLVYPL2L0|EMAN|17|12|2|6|5|18:3:2:12,19:3:3:12
#QLLPQV8VJ|uhlisuh|18|12|2|4|2|18:1:1:12,28:3:1:12
#L8PY0L99|dexd|19|12|1|3|2|20:3:2:12
#PQ98J82PR|F16|20|12|2|5|3|28:2:2:12,31:3:1:11
#9LL9VRPJ2|pickledpigeon23|21|12|0|0|0|
#R00L0CY9C|MiniPekka|22|12|2|6|6|22:3:3:12,8:3:3:12
#Q9J8YYYCJ|CLASHER ADITYA|23|12|1|1|1|23:1:1:12
#QRGG8UCCP|Hey|24|12|0|0|0|
#R0RV2P0U0|Pharah|25|12|2|4|0|23:2:0:12,15:2:0:12
#QGRPYC928|⚡️LSWreckless⚡️|26|12|2|6|6|25:3:3:12,21:3:3:12
#QP08RGVPQ|MACK|27|12|2|6|6|29:3:3:11,30:3:3:11
#GUC8Q08UU|Sen|28|12|2|6|6|27:3:3:12,26:3:3:12
#R22Q89CCU|Stevie Wonder|29|11|2|6|2|23:3:1:12,15:3:1:12
#Q8QQ8RJP9|tyraniann|30|11|0|0|0|
#YRJCLPRG|s.inman|31|11|2|5|3|31:2:2:11,34:3:1:11
#R2GPPJ220|das|32|11|2|6|6|33:3:3:11,32:3:3:11
#98VGCVCCC|Tretor|33|11|2|6|0|32:3:0:11,31:3:0:11
#QUQ0RUG29|rinz|34|11|1|1|1|24:1:1:12
#QJL9ULYY0|high|35|10|2|5|5|34:2:2:11,35:3:3:11
""", False, False),

("266578833","3/21/26","Tashkent","35v35","""
#GQJUGLQRQ|stage6yo|1|15|2|6|4|1:3:3:15,2:3:1:15
#Y0UUGPRRU|Americanpatriot|2|15|2|5|3|2:2:2:15,3:3:1:14
#GRGGPPQ8J|Pam from HR|3|13|2|5|3|4:3:3:13,5:2:0:13
#GJLRURGC2|Cole|4|13|0|0|0|
#QP0CU0UC8|stage5yo|5|13|2|5|1|5:3:1:13,3:2:0:14
#8J2V8998|DE1|6|13|2|5|5|5:2:2:13,6:3:3:13
#GVYJULUQC|Vortex|7|14|2|5|2|7:3:2:13,3:2:0:14
#PGLV2YQC|Kizaru|8|13|1|3|3|8:3:3:14
#8L9J0R2QJ|SWAGMUFFIN90|9|13|0|0|0|
#P9JPJ80CG|Aye|10|12|2|5|0|8:3:0:14,5:2:0:13
#QQCRURLLQ|isaiah|11|12|2|6|4|11:3:3:12,9:3:1:13
#CYPJGVRG|BlurTrigr|12|12|2|5|5|12:3:3:13,9:2:2:13
#R02R82YG9|DandyPickle|13|12|2|4|2|20:3:1:12,7:1:1:13
#GV80Y9L0Y|studkiller|14|12|2|5|0|25:2:0:11,26:3:0:11
#QUJLUR02G|UNSTOPPABLE ADI|15|12|2|6|6|15:3:3:12,13:3:3:13
#GJ20RJ8RP|arius67'|16|12|2|5|5|16:3:3:12,3:2:2:14
#YVCJC0VCQ|Marrow|17|12|2|6|6|17:3:3:12,14:3:3:12
#L8PY0L99|dexd|18|12|0|0|0|
#PQ98J82PR|F16|19|12|2|5|5|20:2:2:12,19:3:3:12
#9LL9VRPJ2|pickledpigeon23|20|12|1|0|0|3:0:0:14
#Q9J8YYYCJ|CLASHER ADITYA|21|12|2|6|6|23:3:3:12,18:3:3:13
#R0RV2P0U0|Pharah|22|12|2|6|6|22:3:3:12,21:3:3:12
#QRGG8UCCP|Hey|23|12|1|2|0|23:2:0:12
#R00L0CY9C|MiniPekka|24|12|2|5|3|20:2:0:12,10:3:3:13
#QGRPYC928|⚡️LSWreckless⚡️|25|12|2|4|3|25:3:3:11,5:1:0:13
#QP08RGVPQ|MACK|26|12|2|6|6|27:3:3:11,28:3:3:11
#GUC8Q08UU|Sen|27|12|2|6|6|24:3:3:12,26:3:3:11
#R22Q89CCU|Stevie Wonder|28|11|2|6|4|29:3:1:11,33:3:3:11
#Q8QQ8RJP9|tyraniann|29|11|1|2|2|29:2:2:11
#YRJCLPRG|s.inman|30|11|2|6|6|32:3:3:11,34:3:3:10
#R2GPPJ220|das|31|11|2|6|6|31:3:3:11,30:3:3:11
#QUQ0RUG29|rinz|32|11|1|3|3|35:3:3:10
#98VGCVCCC|Tretor|33|11|0|0|0|
#GUYQCJCQL|icyace|34|10|0|0|0|
#QJL9ULYY0|high|35|10|0|0|0|
""", False, False),

("266327958","3/19/26","pinoy as one","35v35","""
#GQJUGLQRQ|stage6yo|1|15|2|6|6|1:3:3:16,2:3:3:15
#Y0UUGPRRU|Americanpatriot|2|15|2|6|6|3:3:3:13,4:3:3:13
#GRGGPPQ8J|Pam from HR|3|13|2|6|4|5:3:3:13,20:3:1:12
#QP0CU0UC8|stage5yo|4|13|2|6|4|16:3:3:12,22:3:1:12
#8J2V8998|DE1|5|13|2|3|3|6:3:3:13,1:0:0:16
#PGLV2YQC|Kizaru|6|13|1|3|3|9:3:3:12
#QYQU2JYYC|MR. ASURAN YT|7|13|2|6|6|7:3:3:13,8:3:3:13
#9JGJU90CP|nikola|8|13|0|0|0|
#8L9J0R2QJ|SWAGMUFFIN90|9|13|2|5|0|7:3:0:13,8:2:0:13
#GVYJULUQC|Vortex|10|13|2|6|6|10:3:3:12,11:3:3:12
#PVY82RU0R|Vonwickle|11|12|2|4|4|24:1:1:12,23:3:3:12
#LRY8QRRV0|Flaccid|12|12|0|0|0|
#R02R82YG9|DandyPickle|13|12|2|3|0|20:1:0:12,25:2:0:12
#QUJLUR02G|UNSTOPPABLE ADI|14|12|2|6|6|14:3:3:12,13:3:3:12
#GV80Y9L0Y|studkiller|15|12|2|6|6|15:3:3:12,12:3:3:12
#YVCJC0VCQ|Marrow|16|12|2|4|3|34:3:3:11,18:1:0:12
#GJ20RJ8RP|arius67'|17|12|2|6|4|17:3:3:12,19:3:1:12
#L8PY0L99|dexd|18|12|1|3|3|18:3:3:12
#GLR9PCLCJ|Jack|19|12|2|5|4|24:3:2:12,19:2:2:12
#QLLPQV8VJ|uhlisuh|20|12|2|4|2|20:2:2:12,22:2:0:12
#PQ98J82PR|F16|21|12|2|3|2|24:1:0:12,22:2:2:12
#9LL9VRPJ2|pickledpigeon23|22|12|1|3|3|30:3:3:12
#Q9J8YYYCJ|CLASHER ADITYA|23|12|2|6|6|27:3:3:12,26:3:3:12
#R0RV2P0U0|Pharah|24|12|2|6|4|35:3:3:11,32:3:1:11
#QRGG8UCCP|Hey|25|12|1|2|0|22:2:0:12
#R22Q89CCU|Stevie Wonder|26|11|2|6|4|21:3:3:12,31:3:1:11
#R00L0CY9C|MiniPekka|27|12|2|6|6|28:3:3:11,25:3:3:12
#Q8QQ8RJP9|tyraniann|28|11|1|1|0|28:1:0:11
#L90U8YRUY|Gary|29|11|0|0|0|
#YRJCLPRG|s.inman|30|11|2|4|4|31:2:2:11,32:2:2:11
#R2GPPJ220|das|31|11|2|6|6|29:3:3:11,33:3:3:11
#QUQ0RUG29|rinz|32|11|0|0|0|
#98VGCVCCC|Tretor|33|11|1|3|0|31:3:0:11
#GUYQCJCQL|icyace|34|10|1|2|0|33:2:0:11
#QJL9ULYY0|high|35|10|2|4|0|35:3:0:11,34:1:0:11
""", False, False),

("266040827","3/17/26","patel 786","40v40","""
#GQJUGLQRQ|stage6yo|1|15|2|6|6|1:3:3:15,2:3:3:14
#Y0UUGPRRU|Americanpatriot|2|15|1|3|1|3:3:1:14
#GRGGPPQ8J|Pam from HR|3|13|2|5|4|4:3:3:13,3:2:1:14
#GJLRURGC2|Cole|4|13|1|1|1|6:1:1:13
#QP0CU0UC8|stage5yo|5|13|2|6|0|9:3:0:13,13:3:0:14
#8J2V8998|DE1|6|13|2|4|3|8:3:3:13,3:1:0:14
#Q2RR2UV0U|Lowkey09|7|13|2|4|3|7:1:1:13,15:3:2:12
#PGLV2YQC|Kizaru|8|13|2|6|4|10:3:3:12,16:3:1:12
#QYQU2JYYC|MR. ASURAN YT|9|13|2|4|3|9:3:3:13,2:1:0:14
#GVYJULUQC|Vortex|10|13|2|6|5|5:3:3:13,7:3:2:13
#80JCVLQCY|LILEEAARRTT|11|13|1|3|3|11:3:3:12
#QYU2LPPU2|waseem|12|12|2|5|0|36:3:0:10,16:2:0:12
#8L9J0R2QJ|SWAGMUFFIN90|13|13|2|6|1|20:3:1:12,10:3:0:12
#GPLQQ292C|abhay☠️|14|12|2|5|4|23:2:1:12,17:3:3:12
#YUVCY0P2V|EVAL01|15|12|2|1|0|1:0:0:15,7:1:0:13
#LRY8QRRV0|Flaccid|16|12|2|6|2|24:3:1:12,23:3:1:12
#PVY82RU0R|Vonwickle|17|12|2|3|3|16:2:2:12,15:1:1:12
#R02R82YG9|DandyPickle|18|12|2|5|5|18:3:3:12,20:2:2:12
#QUJLUR02G|UNSTOPPABLE ADI|19|12|2|6|6|19:3:3:12,21:3:3:12
#GV80Y9L0Y|studkiller|20|12|2|6|6|14:3:3:14,13:3:3:14
#YVCJC0VCQ|Marrow|21|12|2|6|6|22:3:3:12,12:3:3:12
#L8PY0L99|dexd|22|12|0|0|0|
#8QVUVYJVY|U.O.E.N.O_702|23|12|2|4|4|23:1:1:12,26:3:3:12
#GJ20RJ8RP|arius67'|24|12|2|4|3|6:3:2:13,3:1:1:14
#PQ98J82PR|F16|25|12|2|3|1|29:3:1:11,15:0:0:12
#9LL9VRPJ2|pickledpigeon23|26|12|0|0|0|
#QLLPQV8VJ|uhlisuh|27|12|2|3|3|27:3:3:12,26:0:0:12
#Q9J8YYYCJ|CLASHER ADITYA|28|12|2|5|5|30:3:3:11,24:2:2:12
#R0RV2P0U0|Pharah|29|12|2|6|3|28:3:3:11,33:3:0:12
#GQQ0Q8QRR|spectazen|30|12|2|6|2|32:3:1:11,31:3:1:11
#QULV9YVCR|cheessy|31|12|2|4|4|32:2:2:11,31:2:2:11
#R22Q89CCU|Stevie Wonder|32|11|2|4|0|38:3:0:10,7:1:0:13
#R00L0CY9C|MiniPekka|33|11|2|5|5|33:3:3:11,29:2:2:11
#Q8QQ8RJP9|tyraniann|34|11|2|4|0|32:2:0:11,31:2:0:11
#L90U8YRUY|Gary|35|11|2|6|6|35:3:3:11,34:3:3:11
#GY09LVRC8|wyat|36|12|0|0|0|
#R2GPPJ220|das|37|11|2|6|6|36:3:3:10,37:3:3:10
#QUQ0RUG29|rinz|38|11|1|3|3|38:3:3:10
#98VGCVCCC|Tretor|39|11|2|6|0|35:3:0:11,31:3:0:11
#QJL9ULYY0|high|40|10|2|6|6|40:3:3:9,39:3:3:10
""", False, False),

("265742304","3/14/26","FURIA NORTEÑA","45v45","""
#GQJUGLQRQ|stage6yo|1|15|2|5|5|2:3:3:15,1:2:2:18
#Y0UUGPRRU|Americanpatriot|2|15|2|6|4|3:3:3:15,23:3:1:12
#P8QVULP2R|Dragon|3|14|2|6|3|5:3:1:14,18:3:2:12
#GRGGPPQ8J|Pam from HR|4|13|2|6|6|7:3:3:14,4:3:3:14
#GJLRURGC2|Cole|5|13|2|5|5|5:2:2:14,6:3:3:14
#QP0CU0UC8|stage5yo|6|13|2|6|6|12:3:3:13,17:3:3:12
#8J2V8998|DE1|7|13|2|6|6|11:3:3:13,9:3:3:13
#Q2RR2UV0U|Lowkey09|8|13|2|4|4|15:3:3:13,10:1:1:13
#PGLV2YQC|Kizaru|9|13|2|6|6|14:3:3:13,16:3:3:12
#GVYJULUQC|Vortex|10|13|2|6|5|10:3:2:13,8:3:3:14
#80JCVLQCY|LILEEAARRTT|11|13|2|5|1|19:2:0:12,20:3:1:12
#QYU2LPPU2|waseem|12|12|2|1|0|23:0:0:12,25:1:0:13
#8L9J0R2QJ|SWAGMUFFIN90|13|12|0|0|0|
#QJUCJ0GCR|SM BB|14|12|0|0|0|
#QYQU2JYYC|MR. ASURAN YT|15|13|2|6|2|19:3:1:12,25:3:1:13
#2RVYP0PUC|RIOT|16|12|2|4|4|27:3:3:12,24:1:1:12
#GPLQQ292C|abhay☠️|17|12|2|6|3|24:3:2:12,31:3:1:12
#YUVCY0P2V|EVAL01|18|12|2|4|1|25:1:0:13,41:3:1:12
#LRY8QRRV0|Flaccid|19|12|2|5|3|30:3:3:12,16:2:0:12
#R02R82YG9|DandyPickle|20|12|1|2|2|20:2:2:12
#PVY82RU0R|Vonwickle|21|12|2|3|2|41:2:1:12,18:1:1:12
#QUJLUR02G|UNSTOPPABLE ADI|22|12|2|6|6|22:3:3:12,21:3:3:12
#GYG9GJ2RL|Appu@king|23|12|0|0|0|
#L8JJQU9CP|luna|24|12|0|0|0|
#YVCJC0VCQ|Marrow|25|12|2|5|5|25:2:2:13,34:3:3:12
#GV80Y9L0Y|studkiller|26|12|2|6|6|26:3:3:12,35:3:3:12
#L8PY0L99|dexd|27|12|0|0|0|
#8QVUVYJVY|U.O.E.N.O_702|28|12|2|6|6|28:3:3:13,29:3:3:12
#GJ20RJ8RP|arius67'|29|12|2|5|3|13:3:3:13,5:2:0:14
#9LL9VRPJ2|pickledpigeon23|30|12|2|2|2|23:2:2:12,17:0:0:12
#QLLPQV8VJ|uhlisuh|31|12|2|5|5|31:2:2:12,36:3:3:12
#R0RV2P0U0|Pharah|32|12|2|6|6|32:3:3:12,33:3:3:12
#GP9YCVRP2|Carson|33|12|0|0|0|
#GQQ0Q8QRR|spectazen|34|12|2|4|1|40:3:1:12,41:1:0:12
#QULV9YVCR|cheessy|35|12|1|2|2|19:2:2:12
#GQQQYQVCG|top attack|36|12|0|0|0|
#GPV2CGGYC|TheSlayer|37|11|0|0|0|
#R22Q89CCU|Stevie Wonder|38|11|2|6|6|38:3:3:13,37:3:3:12
#R00L0CY9C|MiniPekka|39|11|2|5|4|39:3:2:12,44:2:2:11
#Q8QQ8RJP9|tyraniann|40|11|2|3|2|40:2:2:12,41:1:0:12
#L90U8YRUY|Gary|41|11|2|5|1|44:3:1:11,41:2:0:12
#YRJCLPRG|s.inman|42|11|2|2|2|41:1:1:12,39:1:1:12
#R2GPPJ220|das|43|11|2|6|6|43:3:3:12,42:3:3:12
#QUQ0RUG29|rinz|44|11|2|4|3|45:3:3:11,41:1:0:12
#QJL9ULYY0|high|45|10|2|3|0|41:1:0:12,40:2:0:12
""", False, False),

("265485251","3/12/26","BD KiNG","45v45","""
#GQJUGLQRQ|stage6yo|1|15|2|6|3|1:3:3:15,2:3:0:15
#Y0UUGPRRU|Americanpatriot|2|15|2|6|3|2:3:3:15,?:3:0:12
#P8QVULP2R|Dragon|3|14|2|6|2|3:3:1:14,14:3:1:12
#GRGGPPQ8J|Pam from HR|4|13|2|6|4|4:3:3:14,5:3:1:13
#QP0CU0UC8|stage5yo|5|13|2|6|6|19:3:3:12,31:3:3:12
#GJLRURGC2|Cole|6|13|2|5|5|6:3:3:13,5:2:2:13
#8J2V8998|DE1|7|13|2|6|6|7:3:3:13,8:3:3:13
#Q2RR2UV0U|Lowkey09|8|13|2|3|0|23:1:0:12,30:2:0:12
#GVYJULUQC|Vortex|9|13|2|6|6|9:3:3:13,10:3:3:13
#8L9J0R2QJ|SWAGMUFFIN90|10|12|2|6|2|30:3:1:12,28:3:1:12
#PGLV2YQC|Kizaru|11|13|2|6|6|11:3:3:13,12:3:3:13
#QJUCJ0GCR|SM BB|12|12|0|0|0|
#QYQU2JYYC|MR. ASURAN YT|13|12|2|6|4|26:3:1:12,42:3:3:10
#R02R82YG9|DandyPickle|14|12|2|6|6|16:3:3:13,13:3:3:13
#YUVCY0P2V|EVAL01|15|12|2|6|2|15:3:1:12,17:3:1:12
#80JCVLQCY|LILEEAARRTT|16|12|2|6|2|23:3:1:12,27:3:1:12
#QUJLUR02G|UNSTOPPABLE ADI|17|12|2|5|5|17:2:2:12,18:3:3:12
#GYG9GJ2RL|Appu@king|18|12|0|0|0|
#L8JJQU9CP|luna|19|12|0|0|0|
#YVCJC0VCQ|Marrow|20|12|2|6|4|20:3:3:12,29:3:1:12
#L8PY0L99|dexd|21|12|0|0|0|
#8QVUVYJVY|U.O.E.N.O_702|22|12|2|6|6|22:3:3:12,35:3:3:12
#GV80Y9L0Y|studkiller|23|12|2|5|5|23:2:2:12,33:3:3:13
#GJ20RJ8RP|arius67'|24|12|2|5|5|3:2:2:14,21:3:3:13
#PQ98J82PR|F16|25|12|1|3|3|25:3:3:12
#9LL9VRPJ2|pickledpigeon23|26|12|2|2|2|31:0:0:12,29:2:2:12
#QLLPQV8VJ|uhlisuh|27|12|2|5|5|27:2:2:12,32:3:3:12
#R0RV2P0U0|Pharah|28|12|2|2|2|28:2:2:12,32:0:0:12
#GP9YCVRP2|Carson|29|12|0|0|0|
#GQQ0Q8QRR|spectazen|30|12|1|1|0|28:1:0:12
#QULV9YVCR|cheessy|31|12|2|4|4|30:2:2:12,26:2:2:12
#L90UYRRJQ|SHAYAN|32|12|2|4|4|15:2:2:12,14:2:2:12
#R22Q89CCU|Stevie Wonder|33|11|2|5|1|37:3:1:11,30:2:0:12
#GPV2CGGYC|TheSlayer|34|11|0|0|0|
#9U9GJPUCP|SpaceCowboy017|35|11|1|1|0|37:1:0:11
#R00L0CY9C|MiniPekka|36|11|2|6|6|34:3:3:12,38:3:3:11
#Q8QQ8RJP9|tyraniann|37|11|2|2|2|37:2:2:11,30:0:0:12
#L90U8YRUY|Gary|38|11|0|0|0|
#YRJCLPRG|s.inman|39|11|2|5|3|39:3:3:11,37:2:0:11
#R2GPPJ220|das|40|11|4|12|9|40:3:3:11,36:3:3:12,?:3:3:10,?:3:0:10
#98VGCVCCC|Tretor|41|10|0|0|0|
#GL98VJQ8R|blackgamerxx5|42|10|0|0|0|
#QUQ0RUG29|rinz|43|10|2|6|6|43:3:3:11,41:3:3:11
#GUYQCJCQL|icyace|44|10|0|0|0|
#QJL9ULYY0|high|45|10|2|6|6|45:3:3:8,44:3:3:9
""", False, False),

("8LV88URGJ","3/10/26","KYCLAN","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|3|3|1:3:3:15
#Y0UUGPRRU|Americanpatriot|2|15|1|3|3|2:3:3:15
#LC020U2Q|drybonez|3|14|1|1|1|3:1:1:15
#GRGGPPQ8J|Pam from HR|4|13|1|2|2|4:2:2:16
#8C88LQ9UU|YALL HEIFERS|5|13|1|3|3|19:3:3:10
#QP0CU0UC8|stage5yo|6|13|1|3|3|6:3:3:12
#GJLRURGC2|Cole|7|13|1|3|3|7:3:3:12
#8J2V8998|DE1|8|13|1|2|2|5:2:2:13
#Q2RR2UV0U|naman the pro|9|13|1|3|3|9:3:3:11
#GVYJULUQC|Vortex|10|13|1|3|3|10:3:3:11
#QYQU2JYYC|MR. ASURAN YT|11|12|1|3|3|11:3:3:11
#PGLV2YQC|Kizaru|12|12|1|3|3|12:3:3:11
#8L9J0R2QJ|SWAGMUFFIN90|13|12|1|3|3|13:3:3:11
#R02R82YG9|DandyPickle|14|12|1|3|3|14:3:3:11
#QUJLUR02G|UNSTOPPABLE ADI|15|12|1|3|3|15:3:3:11
#YVCJC0VCQ|Marrow|16|12|1|3|3|16:3:3:11
#L8PY0L99|dexd|17|12|1|3|3|23:3:3:10
#GV80Y9L0Y|studkiller|18|12|1|3|3|18:3:3:10
#GJ20RJ8RP|arius67'|19|12|1|3|3|8:3:3:12
#9LL9VRPJ2|pickledpigeon23|20|12|1|3|3|20:3:3:10
#R0RV2P0U0|Pharah|21|12|1|3|3|21:3:3:10
#GQQ0Q8QRR|spectazen|22|12|1|3|3|22:3:3:10
#L90UYRRJQ|SHAYAN|23|11|1|3|3|17:3:3:10
#R22Q89CCU|Stevie Wonder|24|11|1|3|3|24:3:3:11
#L90U8YRUY|Gary|25|11|1|3|3|25:3:3:10
#QJY9VGQPQ|skull kid|26|11|0|0|0|
#R2GPPJ220|das|27|11|1|3|3|27:3:3:10
#98VGCVCCC|Tretor|28|10|1|3|3|28:3:3:10
#QUQ0RUG29|rinz|29|10|1|3|3|29:3:3:10
#GUYQCJCQL|icyace|30|10|1|3|3|30:3:3:9
""", False, True),

("8LUVGV9C0","3/9/26","Legionnaire","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|3|3|1:3:3:16
#Y0UUGPRRU|Americanpatriot|2|15|1|3|3|2:3:3:14
#LC020U2Q|drybonez|3|14|1|3|3|3:3:3:14
#GRGGPPQ8J|Pam from HR|4|13|1|3|3|4:3:3:13
#8C88LQ9UU|YALL HEIFERS|5|13|0|0|0|
#QP0CU0UC8|stage5yo|6|13|1|2|2|6:2:2:13
#GJLRURGC2|Cole|7|13|1|3|3|7:3:3:13
#8J2V8998|DE1|8|13|1|3|3|8:3:3:13
#Q2RR2UV0U|naman the pro|9|13|1|3|3|9:3:3:13
#GVYJULUQC|Vortex|10|13|1|2|2|10:2:2:13
#PGLV2YQC|Kizaru|11|12|1|2|2|11:2:2:13
#QYQU2JYYC|MR. ASURAN YT|12|12|1|3|3|12:3:3:13
#8L9J0R2QJ|SWAGMUFFIN90|13|12|1|3|3|22:3:3:12
#GPG8GJ0JL|Tenakazi00|14|12|0|0|0|
#R02R82YG9|DandyPickle|15|12|1|3|3|15:3:3:13
#QUJLUR02G|UNSTOPPABLE ADI|16|12|1|3|3|16:3:3:13
#YVCJC0VCQ|Marrow|17|12|1|3|3|17:3:3:12
#L8PY0L99|dexd|18|12|1|2|2|19:2:2:12
#GYQR220P0|pablo|19|12|0|0|0|
#GV80Y9L0Y|studkiller|20|12|1|3|3|20:3:3:12
#9LL9VRPJ2|pickledpigeon23|21|12|1|1|1|21:1:1:12
#GJ20RJ8RP|arius67'|22|12|1|3|3|13:3:3:13
#R0RV2P0U0|Pharah|23|12|1|2|2|23:2:2:12
#GQQ0Q8QRR|spectazen|24|12|1|3|3|24:3:3:12
#L90UYRRJQ|SHAYAN|25|11|1|3|3|30:3:3:12
#R22Q89CCU|Stevie Wonder|26|11|1|3|3|26:3:3:12
#L90U8YRUY|Gary|27|11|1|3|3|27:3:3:13
#R2GPPJ220|das|28|11|1|3|3|28:3:3:12
#98VGCVCCC|Tretor|29|10|1|3|3|29:3:3:12
#QUQ0RUG29|rinz|30|10|1|1|1|25:1:1:12
""", False, True),

("8LUC82QYP","3/8/26","akatski DZ","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|3|3|4:3:3:14
#Y0UUGPRRU|Americanpatriot|2|15|0|0|0|
#LC020U2Q|drybonez|3|14|1|2|2|3:2:2:14
#GRGGPPQ8J|Pam from HR|4|13|1|3|3|7:3:3:13
#8C88LQ9UU|YALL HEIFERS|5|13|1|3|3|22:3:3:11
#GJLRURGC2|Cole|6|13|1|3|3|6:3:3:14
#8J2V8998|DE1|7|13|1|2|2|14:2:2:12
#Q2RR2UV0U|naman the pro|8|13|1|2|2|8:2:2:13
#GVYJULUQC|Vortex|9|13|1|1|1|9:1:1:13
#QP0CU0UC8|stage5yo|10|13|1|3|3|10:3:3:13
#QYQU2JYYC|MR. ASURAN YT|11|12|1|3|3|11:3:3:13
#PGLV2YQC|Kizaru|12|12|1|1|1|12:1:1:13
#8L9J0R2QJ|SWAGMUFFIN90|13|12|1|2|2|16:2:2:12
#GPG8GJ0JL|Tenakazi00|14|12|0|0|0|
#R02R82YG9|DandyPickle|15|12|1|3|3|15:3:3:12
#YUVCY0P2V|EVAL01|16|12|1|0|0|7:0:0:13
#QUJLUR02G|UNSTOPPABLE ADI|17|12|1|3|3|17:3:3:12
#YVCJC0VCQ|Marrow|18|12|1|3|3|18:3:3:12
#L8PY0L99|dexd|19|12|1|3|3|19:3:3:12
#GYQR220P0|pablo|20|12|0|0|0|
#GV80Y9L0Y|studkiller|21|12|1|3|3|21:3:3:11
#GJ20RJ8RP|arius67'|22|12|1|1|1|13:1:1:13
#GQQ0Q8QRR|spectazen|23|12|1|3|3|23:3:3:11
#R0RV2P0U0|Pharah|24|12|1|3|3|24:3:3:10
#L90UYRRJQ|SHAYAN|25|11|1|3|3|20:3:3:11
#R22Q89CCU|Stevie Wonder|26|11|0|0|0|
#L90U8YRUY|Gary|27|11|1|3|3|27:3:3:9
#R2GPPJ220|das|28|11|1|3|3|28:3:3:9
#98VGCVCCC|Tretor|29|10|1|3|3|29:3:3:9
#QUQ0RUG29|rinz|30|10|1|3|3|30:3:3:9
""", False, True),

("8LUGGL2RU","3/7/26","Mahan","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|2|2|4:2:2:16
#Y0UUGPRRU|Americanpatriot|2|15|0|0|0|
#LC020U2Q|drybonez|3|14|1|2|2|7:2:2:15
#GRGGPPQ8J|Pam from HR|4|13|1|2|1|8:2:1:15
#8C88LQ9UU|YALL HEIFERS|5|13|1|2|2|5:2:2:16
#GJLRURGC2|Cole|6|13|1|1|1|6:1:1:15
#8J2V8998|DE1|7|13|1|2|2|9:2:2:15
#Q2RR2UV0U|naman the pro|8|13|1|1|1|8:1:1:15
#QP0CU0UC8|stage5yo|9|12|1|1|1|10:1:1:14
#QYQU2JYYC|MR. ASURAN YT|10|12|1|3|1|25:3:1:9
#PGLV2YQC|Kizaru|11|12|1|2|2|11:2:2:14
#8L9J0R2QJ|SWAGMUFFIN90|12|12|1|2|2|25:2:2:13
#GPG8GJ0JL|Tenakazi00|13|12|0|0|0|
#R02R82YG9|DandyPickle|14|12|1|3|3|14:3:3:12
#YUVCY0P2V|EVAL01|15|12|1|3|3|15:3:3:12
#QUJLUR02G|UNSTOPPABLE ADI|16|12|1|3|3|16:3:3:12
#YVCJC0VCQ|Marrow|17|12|1|2|2|18:2:2:12
#L8PY0L99|dexd|18|12|1|3|3|20:3:3:10
#GV80Y9L0Y|studkiller|19|12|1|3|3|19:3:3:11
#GYQR220P0|pablo|20|12|1|3|3|21:3:3:10
#GJ20RJ8RP|arius67'|21|12|1|3|3|13:3:3:13
#GVYJULUQC|Vortex|22|13|1|3|3|22:3:3:10
#GQQ0Q8QRR|spectazen|23|12|1|3|3|23:3:3:8
#R0RV2P0U0|Pharah|24|12|1|3|3|24:3:3:9
#L90UYRRJQ|SHAYAN|25|11|1|3|3|17:3:3:12
#R22Q89CCU|Stevie Wonder|26|11|1|3|3|26:3:3:8
#L90U8YRUY|Gary|27|11|1|3|3|27:3:3:8
#R2GPPJ220|das|28|11|1|3|3|28:3:3:6
#GU8Y8Q2Y2|Lupe|29|11|1|3|3|29:3:3:4
#98VGCVCCC|Tretor|30|10|1|3|3|30:3:3:3
""", False, True),

("8LUL2CUV0","3/6/26","TAMBAY 0.4","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|3|3|1:3:3:16
#Y0UUGPRRU|Americanpatriot|2|15|1|2|2|2:2:2:15
#LC020U2Q|drybonez|3|14|1|2|2|3:2:2:15
#GRGGPPQ8J|Pam from HR|4|13|1|1|1|4:1:1:14
#8C88LQ9UU|YALL HEIFERS|5|13|1|2|2|5:2:2:14
#GJLRURGC2|Cole|6|13|1|2|2|6:2:2:14
#8J2V8998|DE1|7|13|1|2|2|7:2:2:13
#Q2RR2UV0U|naman the pro|8|13|1|1|1|8:1:1:13
#QP0CU0UC8|stage5yo|9|12|1|3|3|26:3:3:10
#PGLV2YQC|Kizaru|10|12|1|2|2|10:2:2:13
#QYQU2JYYC|MR. ASURAN YT|11|12|1|3|3|11:3:3:13
#8L9J0R2QJ|SWAGMUFFIN90|12|12|1|2|2|12:2:2:12
#GPG8GJ0JL|Tenakazi00|13|12|1|3|3|13:3:3:12
#R02R82YG9|DandyPickle|14|12|1|3|3|14:3:3:12
#YUVCY0P2V|EVAL01|15|12|1|3|3|15:3:3:12
#QUJLUR02G|UNSTOPPABLE ADI|16|12|1|3|3|16:3:3:12
#L8PY0L99|dexd|17|12|1|3|3|17:3:3:12
#YVCJC0VCQ|Marrow|18|12|1|2|2|18:2:2:12
#8QVUVYJVY|U.O.E.N.O_702|19|12|1|3|3|21:3:3:11
#GV80Y9L0Y|studkiller|20|12|1|3|3|20:3:3:11
#GYQR220P0|pablo|21|12|1|3|3|22:3:3:11
#GJ20RJ8RP|arius67'|22|12|1|3|3|9:3:3:13
#GVYJULUQC|Vortex|23|12|1|3|3|23:3:3:10
#GQQ0Q8QRR|spectazen|24|12|1|3|3|24:3:3:10
#R0RV2P0U0|Pharah|25|12|1|3|3|25:3:3:10
#L90UYRRJQ|SHAYAN|26|11|1|3|3|19:3:3:11
#R22Q89CCU|Stevie Wonder|27|11|1|3|3|27:3:3:10
#GPV2CGGYC|TheSlayer|28|11|1|3|3|28:3:3:10
#L90U8YRUY|Gary|29|11|1|3|3|29:3:3:10
#R2GPPJ220|das|30|11|1|3|3|30:3:3:10
""", False, True),

("8LU9QV89P","3/5/26","RealmofAdalan","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|3|3|25:3:3:14
#Y0UUGPRRU|Americanpatriot|2|15|0|0|0|
#LC020U2Q|drybonez|3|14|1|2|2|3:2:2:17
#GRGGPPQ8J|Pam from HR|4|13|1|2|2|4:2:2:17
#8C88LQ9UU|YALL HEIFERS|5|13|1|2|2|24:2:2:14
#GJLRURGC2|Cole|6|13|1|1|1|27:1:1:14
#8J2V8998|DE1|7|13|1|2|2|16:2:2:15
#Q2RR2UV0U|naman the pro|8|13|1|1|1|8:1:1:16
#QP0CU0UC8|stage5yo|9|12|1|0|0|9:0:0:17
#QYQU2JYYC|MR. ASURAN YT|10|12|1|1|1|10:1:1:16
#PGLV2YQC|Kizaru|11|12|1|0|0|11:0:0:15
#8L9J0R2QJ|SWAGMUFFIN90|12|12|1|1|1|17:1:1:15
#GPG8GJ0JL|Tenakazi00|13|12|1|1|1|13:1:1:16
#R02R82YG9|DandyPickle|14|12|1|2|2|29:2:2:13
#YUVCY0P2V|EVAL01|15|12|1|2|2|15:2:2:15
#QUJLUR02G|UNSTOPPABLE ADI|16|12|1|0|0|16:0:0:15
#YVCJC0VCQ|Marrow|17|12|1|1|1|19:1:1:15
#L8PY0L99|dexd|18|12|1|1|1|18:1:1:15
#8QVUVYJVY|U.O.E.N.O_702|19|12|0|0|0|
#GV80Y9L0Y|studkiller|20|12|1|1|1|20:1:1:15
#GYQR220P0|pablo|21|12|0|0|0|
#GJ20RJ8RP|arius67'|22|12|1|2|2|22:2:2:15
#GVYJULUQC|Vortex|23|12|1|1|1|23:1:1:15
#GQQ0Q8QRR|spectazen|24|12|1|0|0|26:0:0:14
#R0RV2P0U0|Pharah|25|12|1|0|0|25:0:0:14
#L90UYRRJQ|SHAYAN|26|11|1|2|2|30:2:2:13
#R22Q89CCU|Stevie Wonder|27|11|1|0|0|27:0:0:14
#GPV2CGGYC|TheSlayer|28|11|0|0|0|
#L90U8YRUY|Gary|29|11|1|1|0|28:1:0:14
#R2GPPJ220|das|30|11|1|1|1|28:1:1:14
""", False, True),

("8LU2822CG","3/4/26","Team Twilight","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|1|1|1:1:1:15
#Y0UUGPRRU|Americanpatriot|2|15|1|3|2|1:3:2:15
#LC020U2Q|drybonez|3|14|1|3|3|3:3:3:12
#GRGGPPQ8J|Pam from HR|4|13|1|3|3|13:3:3:10
#8C88LQ9UU|YALL HEIFERS|5|13|1|3|3|5:3:3:11
#GJLRURGC2|Cole|6|13|1|3|3|6:3:3:12
#8J2V8998|DE1|7|13|1|3|3|7:3:3:11
#Q2RR2UV0U|naman the pro|8|13|1|3|3|2:3:3:13
#QP0CU0UC8|stage5yo|9|12|1|3|3|9:3:3:11
#PGLV2YQC|Kizaru|10|12|1|3|3|10:3:3:10
#QYQU2JYYC|MR. ASURAN YT|11|12|1|3|3|11:3:3:10
#8L9J0R2QJ|SWAGMUFFIN90|12|12|1|3|3|12:3:3:10
#GPG8GJ0JL|Tenakazi00|13|12|1|3|3|4:3:3:12
#R02R82YG9|DandyPickle|14|12|1|3|3|14:3:3:10
#YUVCY0P2V|EVAL01|15|12|1|3|3|15:3:3:10
#QUJLUR02G|UNSTOPPABLE ADI|16|12|1|3|3|16:3:3:10
#YVCJC0VCQ|Marrow|17|12|1|3|3|17:3:3:10
#L8PY0L99|dexd|18|12|1|3|3|18:3:3:10
#GYQR220P0|pablo|19|12|1|2|2|19:2:2:10
#GV80Y9L0Y|studkiller|20|12|1|3|3|20:3:3:11
#GVYJULUQC|Vortex|21|12|1|3|3|21:3:3:11
#GQQ0Q8QRR|spectazen|22|12|1|3|3|22:3:3:10
#L90UYRRJQ|SHAYAN|23|11|1|3|3|23:3:3:9
#GJ20RJ8RP|arius67'|24|12|1|3|3|24:3:3:9
#R22Q89CCU|Stevie Wonder|25|11|1|3|3|25:3:3:9
#R0RV2P0U0|Pharah|26|12|1|3|3|26:3:3:9
#QVYQR82GC|Captain4550LE|27|11|0|0|0|
#GPV2CGGYC|TheSlayer|28|11|1|3|3|28:3:3:9
#L90U8YRUY|Gary|29|11|1|3|3|29:3:3:10
#R2GPPJ220|das|30|11|1|3|3|30:3:3:9
""", False, True),

("265174591","3/2/26","kings of coc","45v45","""
#GQJUGLQRQ|stage6yo|1|15|2|5|5|1:3:3:15,2:2:2:15
#Y0UUGPRRU|Americanpatriot|2|15|2|6|4|2:3:1:15,5:3:3:13
#LC020U2Q|drybonez|3|14|2|6|6|3:3:3:16,4:3:3:13
#GRGGPPQ8J|Pam from HR|4|13|2|6|6|7:3:3:13,8:3:3:13
#GJLRURGC2|Cole|5|13|2|5|4|15:3:2:12,16:2:2:12
#8J2V8998|DE1|6|13|2|6|6|10:3:3:13,6:3:3:13
#Q2RR2UV0U|naman the pro|7|13|0|0|0|
#QP0CU0UC8|stage5yo|8|12|2|3|3|11:1:1:12,14:2:2:12
#QYQU2JYYC|MR. ASURAN YT|9|12|2|5|1|14:2:0:12,16:3:1:12
#PGLV2YQC|Kizaru|10|12|2|6|5|9:3:3:14,11:3:2:12
#8L9J0R2QJ|SWAGMUFFIN90|11|12|0|0|0|
#8YQV9GC2|_Cooper_|12|12|0|0|0|
#GPG8GJ0JL|Tenakazi00|13|12|0|0|0|
#YUVCY0P2V|EVAL01|14|12|2|2|0|20:1:0:12,17:1:0:12
#QUJLUR02G|UNSTOPPABLE ADI|15|12|2|4|4|15:1:1:12,18:3:3:12
#YVCJC0VCQ|Marrow|16|12|2|3|0|17:1:0:12,16:2:0:12
#8QVUVYJVY|U.O.E.N.O_702|17|12|2|5|4|24:3:3:11,17:2:1:12
#9LL9VRPJ2|pickledpigeon23|18|12|2|2|2|20:1:1:12,17:1:1:12
#GYQR220P0|pablo|19|12|0|0|0|
#GQQ0Q8QRR|spectazen|20|12|2|6|4|29:3:3:11,31:3:1:11
#GVYJULUQC|Vortex|21|12|2|6|6|23:3:3:12,22:3:3:12
#L8PY0L99|dexd|22|12|2|5|2|20:3:2:12,17:2:0:12
#L90UYRRJQ|SHAYAN|23|11|0|0|0|
#GJ20RJ8RP|arius67'|24|11|2|6|6|12:3:3:12,13:3:3:12
#GV80Y9L0Y|studkiller|25|12|2|6|6|25:3:3:11,19:3:3:12
#R22Q89CCU|Stevie Wonder|26|11|2|6|6|26:3:3:11,27:3:3:11
#QVYQR82GC|Captain4550LE|27|11|0|0|0|
#R0RV2P0U0|Pharah|28|11|2|6|6|28:3:3:11,21:3:3:12
#GJYQVY0L0|finnnnn|29|11|2|6|5|37:3:3:11,40:3:2:10
#GRGCYL0L8|Red|30|11|0|0|0|
#GPV2CGGYC|TheSlayer|31|11|0|0|0|
#L90U8YRUY|Gary|32|11|2|6|6|32:3:3:11,33:3:3:11
#PGY2202Y9|Rampage|33|11|0|0|0|
#QJY9VGQPQ|skull kid|34|11|2|5|5|31:2:2:11,30:3:3:11
#YRJCLPRG|s.inman|35|11|2|6|4|34:3:3:11,39:3:1:10
#Q9QJUL2Y9|Darknight2|36|11|0|0|0|
#GRPCL88VP|hdhdh|37|11|0|0|0|
#LVJ8PQ2L8|Dashinaw|38|11|2|6|6|36:3:3:11,35:3:3:11
#R2GPPJ220|das|39|10|2|4|0|31:2:0:11,33:2:0:11
#GU8Y8Q2Y2|Lupe|40|10|2|6|6|42:3:3:9,43:3:3:9
#98VGCVCCC|Tretor|41|10|0|0|0|
#QUQ0RUG29|rinz|42|10|2|6|6|38:3:3:11,41:3:3:9
#GL98VJQ8R|blackgamerxx5|43|10|2|3|3|40:1:1:10,39:2:2:10
#GUYQCJCQL|icyace|44|10|0|0|0|
#QJL9ULYY0|high|45|10|2|6|6|45:3:3:9,44:3:3:9
""", False, False),

("264897062","2/27/26","anonimous Tow","40v40","""
#GQJUGLQRQ|stage6yo|1|15|2|5|5|3:3:3:15,1:2:2:16
#Y0UUGPRRU|Americanpatriot|2|15|2|5|2|5:2:1:14,4:3:1:14
#QG8GCGYGV|Luke|3|16|0|0|0|
#GRGGPPQ8J|Pam from HR|4|13|2|2|2|4:1:1:14,5:1:1:14
#GJLRURGC2|Cole|5|13|2|4|4|6:1:1:13,7:3:3:12
#Q2RR2UV0U|naman the pro|6|13|2|5|2|17:3:2:12,11:2:0:12
#GYQ0LC9L2|winmaung246|7|13|0|0|0|
#8J2V8998|DE1|8|13|2|6|6|9:3:3:12,8:3:3:12
#QP0CU0UC8|stage5yo|9|12|2|3|2|2:1:1:15,6:2:1:13
#QYQU2JYYC|MR. ASURAN YT|10|12|2|6|2|18:3:1:12,11:3:1:12
#PGLV2YQC|Kizaru|11|12|2|5|5|11:2:2:12,10:3:3:12
#8L9J0R2QJ|SWAGMUFFIN90|12|12|2|2|1|5:0:0:14,2:2:1:15
#GPG8GJ0JL|Tenakazi00|13|12|2|6|6|15:3:3:12,12:3:3:12
#YUVCY0P2V|EVAL01|14|12|2|6|6|14:3:3:12,13:3:3:12
#QUJLUR02G|UNSTOPPABLE ADI|15|12|2|6|6|31:3:3:11,34:3:3:11
#YVCJC0VCQ|Marrow|16|12|2|5|5|18:2:2:12,16:3:3:12
#8QVUVYJVY|U.O.E.N.O_702|17|12|1|1|1|17:1:1:12
#GYQR220P0|pablo|18|12|2|6|6|25:3:3:11,28:3:3:11
#GQQ0Q8QRR|spectazen|19|12|2|6|4|32:3:2:11,33:3:2:11
#GVYJULUQC|Vortex|20|12|2|6|6|19:3:3:11,20:3:3:11
#L8PY0L99|dexd|21|12|2|6|6|21:3:3:11,22:3:3:11
#L90UYRRJQ|SHAYAN|22|11|2|6|3|30:3:2:11,29:3:1:11
#GJ20RJ8RP|arius67'|23|11|2|3|1|4:2:1:14,5:1:0:14
#R22Q89CCU|Stevie Wonder|24|11|2|3|1|24:1:1:11,23:2:0:11
#QVYQR82GC|Captain4550LE|25|11|0|0|0|
#R0RV2P0U0|Pharah|26|11|2|6|5|24:3:2:11,26:3:3:11
#GV80Y9L0Y|studkiller|27|11|2|6|6|27:3:3:11,23:3:3:11
#GRGCYL0L8|Red|28|11|0|0|0|
#GPV2CGGYC|TheSlayer|29|11|1|2|2|29:2:2:11
#GRPCL88VP|hdhdh|30|11|2|0|0|33:0:0:11,5:0:0:14
#Q9QJUL2Y9|Darknight2|31|11|0|0|0|
#YRJCLPRG|s.inman|32|11|2|2|2|32:1:1:11,33:1:1:11
#LVJ8PQ2L8|Dashinaw|33|11|2|4|3|35:3:3:11,33:1:0:11
#R2GPPJ220|das|34|10|2|6|6|37:3:3:10,36:3:3:11
#GU8Y8Q2Y2|Lupe|35|10|0|0|0|
#98VGCVCCC|Tretor|36|10|2|6|0|35:3:0:11,34:3:0:11
#QUQ0RUG29|rinz|37|10|2|4|4|38:3:3:10,30:1:1:11
#GL98VJQ8R|blackgamerxx5|38|10|0|0|0|
#GUYQCJCQL|icyace|39|10|1|2|0|35:2:0:11
#QJL9ULYY0|high|40|10|2|6|6|40:3:3:8,39:3:3:9
""", False, False),

("264566387","2/25/26","Thousand Dreams","40v40","""
#GQJUGLQRQ|stage6yo|1|15|2|6|6|1:3:3:14,2:3:3:14
#Y0UUGPRRU|Americanpatriot|2|15|1|3|1|14:3:1:12
#QG8GCGYGV|Luke|3|16|1|3|3|39:3:3:7
#LC020U2Q|drybonez|4|14|2|5|3|8:3:3:14,3:2:0:13
#GRGGPPQ8J|Pam from HR|5|13|2|6|4|5:3:3:13,3:3:1:13
#GJLRURGC2|Cole|6|13|2|5|5|3:2:2:13,9:3:3:14
#GYQ0LC9L2|winmaung246|7|13|0|0|0|
#Q2RR2UV0U|naman the pro|8|13|1|3|0|9:3:0:14
#QP0CU0UC8|stage5yo|9|12|2|6|6|4:3:3:14,30:3:3:11
#8J2V8998|DE1|10|12|2|6|6|7:3:3:15,11:3:3:15
#QYQU2JYYC|MR. ASURAN YT|11|12|2|5|0|4:3:0:14,5:2:0:13
#PGLV2YQC|Kizaru|12|12|2|6|3|12:3:3:13,4:3:0:14
#8L9J0R2QJ|SWAGMUFFIN90|13|12|2|6|1|19:3:1:12,9:3:0:14
#GPG8GJ0JL|Tenakazi00|14|12|0|0|0|
#YUVCY0P2V|EVAL01|15|12|2|6|6|15:3:3:13,16:3:3:12
#QUJLUR02G|UNSTOPPABLE ADI|16|12|2|5|5|14:2:2:12,13:3:3:12
#YVCJC0VCQ|Marrow|17|12|2|6|0|7:3:0:15,12:3:0:13
#GQQ0Q8QRR|spectazen|18|12|2|6|6|18:3:3:12,17:3:3:12
#GVYJULUQC|Vortex|19|12|2|5|5|20:3:3:12,19:2:2:12
#8QVUVYJVY|U.O.E.N.O_702|20|11|2|6|6|22:3:3:12,29:3:3:11
#R22Q89CCU|Stevie Wonder|21|11|0|0|0|
#GYQR220P0|pablo|22|11|2|6|6|26:3:3:11,27:3:3:11
#GJ20RJ8RP|arius67'|23|11|2|6|6|10:3:3:13,6:3:3:13
#R0RV2P0U0|Pharah|24|11|2|6|6|24:3:3:11,23:3:3:11
#GV80Y9L0Y|studkiller|25|11|2|6|6|25:3:3:11,21:3:3:12
#GPV2CGGYC|TheSlayer|26|11|0|0|0|
#PGY2202Y9|Rampage|27|11|0|0|0|
#Q9QJUL2Y9|Darknight2|28|11|0|0|0|
#GRPCL88VP|hdhdh|29|11|2|3|3|19:0:0:12,38:3:3:8
#LVJ8PQ2L8|Dashinaw|30|10|2|6|6|33:3:3:9,31:3:3:11
#GU8Y8Q2Y2|Lupe|31|10|2|6|6|36:3:3:8,40:3:3:7
#R2GPPJ220|das|32|10|2|6|5|32:3:2:10,28:3:3:11
#98VGCVCCC|Tretor|33|10|2|6|0|30:3:0:11,29:3:0:11
#QUQ0RUG29|rinz|34|10|0|0|0|
#GL98VJQ8R|blackgamerxx5|35|10|2|4|4|34:3:3:9,32:1:1:10
#GUYQCJCQL|icyace|36|10|2|6|0|30:3:0:11,29:3:0:11
#QJL9ULYY0|high|37|9|2|6|6|37:3:3:8,35:3:3:9
#YJVV2JRPU|Boat Anchor|38|9|2|5|0|25:3:0:11,31:2:0:11
#R2YQJJ2VV|hog rider 23|39|9|0|0|0|
#GJ2U2VG28|dragon slayer23|40|8|0|0|0|
""", False, False),

("264276684","2/23/26","MYSTIC WORLD⭐","40v40","""
#GQJUGLQRQ|stage6yo|1|15|2|5|3|1:2:2:15,2:3:1:14
#Y0UUGPRRU|Americanpatriot|2|15|2|5|3|8:3:3:13,1:2:0:15
#LC020U2Q|drybonez|3|14|2|5|5|2:2:2:14,3:3:3:14
#GRGGPPQ8J|Pam from HR|4|13|2|6|6|5:3:3:16,6:3:3:16
#GJLRURGC2|Cole|5|13|2|6|3|5:3:0:16,11:3:3:13
#GYQ0LC9L2|winmaung246|6|13|0|0|0|
#Q2RR2UV0U|naman the pro|7|13|2|4|4|15:1:1:12,16:3:3:13
#QP0CU0UC8|stage5yo|8|12|2|6|6|7:3:3:13,9:3:3:16
#8J2V8998|DE1|9|12|2|5|3|15:2:1:12,12:3:2:13
#PGLV2YQC|Kizaru|10|12|1|3|1|37:3:1:10
#8L9J0R2QJ|SWAGMUFFIN90|11|12|2|2|0|12:1:0:13,13:1:0:13
#QYQU2JYYC|MR. ASURAN YT|12|12|2|6|6|17:3:3:12,10:3:3:15
#GPG8GJ0JL|Tenakazi00|13|12|2|4|4|13:3:3:13,20:1:1:13
#YUVCY0P2V|EVAL01|14|12|2|6|4|22:3:2:11,20:3:2:13
#QUJLUR02G|UNSTOPPABLE ADI|15|12|2|6|6|19:3:3:12,14:3:3:12
#YVCJC0VCQ|Marrow|16|12|2|4|4|12:1:1:13,32:3:3:10
#GVYJULUQC|Vortex|17|12|2|3|0|15:1:0:12,23:2:0:11
#GQQ0Q8QRR|spectazen|18|12|2|6|6|18:3:3:13,34:3:3:10
#8QVUVYJVY|U.O.E.N.O_702|19|11|1|3|3|29:3:3:10
#L90UYRRJQ|SHAYAN|20|11|2|3|3|22:1:1:11,23:2:2:11
#R22Q89CCU|Stevie Wonder|21|11|2|6|2|28:3:1:11,30:3:1:11
#GYQR220P0|pablo|22|11|1|3|3|27:3:3:11
#R0RV2P0U0|Pharah|23|11|2|6|6|24:3:3:11,26:3:3:11
#GJ20RJ8RP|arius67'|24|11|2|4|1|15:3:1:12,8:1:0:13
#GV80Y9L0Y|studkiller|25|11|2|6|6|25:3:3:11,21:3:3:13
#GPV2CGGYC|TheSlayer|26|11|2|5|3|28:2:2:11,23:3:1:11
#PGY2202Y9|Rampage|27|11|2|6|0|31:3:0:10,40:3:0:7
#QJY9VGQPQ|skull kid|28|11|2|5|3|30:2:2:11,31:3:1:10
#Q9QJUL2Y9|Darknight2|29|11|0|0|0|
#GV9LYVQCG|TyrantLeo|30|11|0|0|0|
#LVJ8PQ2L8|Dashinaw|31|10|2|5|5|31:2:2:10,33:3:3:10
#GU8Y8Q2Y2|Lupe|32|10|1|1|1|36:1:1:10
#R2GPPJ220|das|33|10|2|6|5|35:3:3:10,36:3:2:10
#98VGCVCCC|Tretor|34|10|2|4|0|33:3:0:10,29:1:0:10
#QUQ0RUG29|rinz|35|10|0|0|0|
#GL98VJQ8R|blackgamerxx5|36|10|2|5|5|38:3:3:9,37:2:2:10
#GQPPPGY9Y|KENNN|37|10|0|0|0|
#GUYQCJCQL|icyace|38|10|2|2|0|36:1:0:10,35:1:0:10
#GR9UUYR2Q|bread|39|10|0|0|0|
#R2YQJJ2VV|hog rider 23|40|9|2|6|6|40:3:3:7,39:3:3:10
""", False, False),

("263971734","2/20/26","team clan","35v35","""
#Y0UUGPRRU|Americanpatriot|1|15|2|6|6|1:3:3:15,2:3:3:15
#LC020U2Q|drybonez|2|14|2|6|2|3:3:1:14,5:3:1:13
#GJLRURGC2|Cole|3|13|2|4|4|3:2:2:14,4:2:2:14
#GYQ0LC9L2|winmaung246|4|13|1|1|0|11:1:0:12
#Q2RR2UV0U|naman the pro|5|13|0|0|0|
#8J2V8998|DE1|6|12|2|4|4|12:2:2:12,11:2:2:12
#PGLV2YQC|Kizaru|7|12|2|4|4|7:1:1:12,9:3:3:12
#QYQU2JYYC|MR. ASURAN YT|8|12|2|4|1|11:3:1:12,4:1:0:14
#GPG8GJ0JL|Tenakazi00|9|12|2|6|6|8:3:3:12,6:3:3:12
#YUVCY0P2V|EVAL01|10|12|2|6|4|23:3:3:11,12:3:1:12
#QUJLUR02G|UNSTOPPABLE ADI|11|12|2|6|5|7:3:2:12,31:3:3:10
#YVCJC0VCQ|Marrow|12|12|2|5|5|15:3:3:12,13:2:2:12
#GVYJULUQC|Vortex|13|12|2|6|4|18:3:3:11,13:3:1:12
#GQQ0Q8QRR|spectazen|14|12|2|6|2|22:3:1:11,14:3:1:12
#L90UYRRJQ|SHAYAN|15|11|2|6|6|27:3:3:10,30:3:3:10
#R22Q89CCU|Stevie Wonder|16|11|2|6|0|22:3:0:11,23:3:0:11
#R0RV2P0U0|Pharah|17|11|2|6|6|16:3:3:11,17:3:3:11
#GJ20RJ8RP|arius67'|18|11|2|4|2|5:1:1:13,4:3:1:14
#GV80Y9L0Y|studkiller|19|11|2|6|6|24:3:3:11,10:3:3:12
#GPV2CGGYC|TheSlayer|20|11|2|6|6|20:3:3:11,19:3:3:11
#L90U8YRUY|Gary|21|11|2|5|4|21:3:3:12,5:2:1:13
#PGY2202Y9|Rampage|22|11|2|4|2|22:2:2:11,12:2:0:12
#QJY9VGQPQ|skull kid|23|11|2|4|2|14:2:2:12,22:2:0:11
#GRPCL88VP|hdhdh|24|11|0|0|0|
#GV9LYVQCG|TyrantLeo|25|11|0|0|0|
#LVJ8PQ2L8|Dashinaw|26|10|0|0|0|
#GU8Y8Q2Y2|Lupe|27|10|2|6|6|26:3:3:10,29:3:3:11
#R2GPPJ220|das|28|10|2|6|6|28:3:3:10,25:3:3:10
#QUQ0RUG29|rinz|29|10|1|3|2|32:3:2:9
#GL98VJQ8R|blackgamerxx5|30|10|2|2|0|22:0:0:11,30:2:0:10
#GQPPPGY9Y|KENNN|31|10|0|0|0|
#GCJRURP22|vishnu _voice|32|10|0|0|0|
#GR9UUYR2Q|bread|33|10|0|0|0|
#QJL9ULYY0|high|34|9|2|6|6|34:3:3:9,33:3:3:9
#R2YQJJ2VV|hog rider 23|35|9|2|4|4|35:3:3:7,32:1:1:9
""", False, False),

("263690262","2/18/26","Dinner Time","40v40","""
#Y0UUGPRRU|Americanpatriot|1|15|2|4|4|2:2:2:15,1:2:2:17
#QG8GCGYGV|Luke|2|16|1|3|1|32:3:1:10
#LC020U2Q|drybonez|3|14|2|6|3|9:3:2:12,3:3:1:14
#GJLRURGC2|Cole|4|13|2|5|5|4:2:2:14,5:3:3:13
#Q2RR2UV0U|naman the pro|5|13|2|4|4|11:2:2:12,10:2:2:12
#8J2V8998|DE1|6|12|2|4|4|6:1:1:13,20:3:3:11
#GYQ0LC9L2|winmaung246|7|13|2|6|3|10:3:1:12,39:3:2:10
#8L9J0R2QJ|SWAGMUFFIN90|8|12|0|0|0|
#PGLV2YQC|Kizaru|9|12|2|4|4|9:1:1:12,8:3:3:12
#QYQU2JYYC|MR. ASURAN YT|10|12|2|6|2|7:3:1:12,24:3:1:11
#GPG8GJ0JL|Tenakazi00|11|12|0|0|0|
#QUJLUR02G|UNSTOPPABLE ADI|12|12|2|6|4|11:3:1:12,31:3:3:10
#YUVCY0P2V|EVAL01|13|12|2|6|6|13:3:3:12,15:3:3:12
#YVCJC0VCQ|Marrow|14|12|2|5|5|14:3:3:12,7:2:2:12
#L90UYRRJQ|SHAYAN|15|11|2|6|6|30:3:3:11,29:3:3:11
#R22Q89CCU|Stevie Wonder|16|11|2|6|6|19:3:3:11,16:3:3:12
#GYQR220P0|pablo|17|11|0|0|0|
#R0RV2P0U0|Pharah|18|11|2|6|6|18:3:3:12,17:3:3:13
#GJ20RJ8RP|arius67'|19|11|2|5|4|3:2:2:14,6:3:2:13
#GVYJULUQC|Vortex|20|12|2|5|5|24:2:2:11,28:3:3:11
#GQQ0Q8QRR|spectazen|21|11|2|6|5|25:3:3:11,33:3:2:10
#GPV2CGGYC|TheSlayer|22|11|2|6|6|22:3:3:11,21:3:3:11
#GV80Y9L0Y|studkiller|23|11|2|6|6|23:3:3:11,12:3:3:12
#PGY2202Y9|Rampage|24|11|0|0|0|
#QJY9VGQPQ|skull kid|25|11|2|6|6|27:3:3:11,26:3:3:11
#GV9LYVQCG|TyrantLeo|26|11|0|0|0|
#GC8QYGP2P|gooper|27|11|0|0|0|
#LVJ8PQ2L8|Dashinaw|28|10|2|6|6|37:3:3:10,38:3:3:11
#GVP9LUJYV|Lorenzone31|29|10|0|0|0|
#GU8Y8Q2Y2|Lupe|30|10|2|6|6|35:3:3:10,36:3:3:10
#R2GPPJ220|das|31|10|2|2|2|32:2:2:10,33:0:0:10
#98VGCVCCC|Tretor|32|10|0|0|0|
#GCV0RJPGC|jesuscrisp|33|11|0|0|0|
#QUQ0RUG29|rinz|34|10|2|2|2|34:1:1:10,39:1:1:10
#GQPPPGY9Y|KENNN|35|10|1|1|0|34:1:0:10
#GL98VJQ8R|blackgamerxx5|36|10|2|4|1|34:3:1:10,32:1:0:10
#GCJRURP22|vishnu _voice|37|10|2|3|2|33:1:1:10,34:2:1:10
#GUYQCJCQL|icyace|38|10|0|0|0|
#GR9UUYR2Q|bread|39|10|0|0|0|
#QJL9ULYY0|high|40|9|1|3|3|40:3:3:9
""", False, False),

("263311736","2/15/26","Maratha","40v40","""
#Y0UUGPRRU|Americanpatriot|1|15|1|3|3|1:3:3:15
#LC020U2Q|drybonez|2|14|2|4|4|2:2:2:15,3:2:2:15
#GJLRURGC2|Cole|3|13|2|5|5|4:2:2:14,5:3:3:13
#8J2V8998|DE1|4|12|2|3|3|8:3:3:12,3:0:0:15
#Q2RR2UV0U|naman the pro|5|12|2|1|0|7:1:0:13,6:0:0:13
#8L9J0R2QJ|SWAGMUFFIN90|6|12|0|0|0|
#PGLV2YQC|Kizaru|7|12|1|2|2|7:2:2:13
#GPG8GJ0JL|Tenakazi00|8|12|1|2|0|6:2:0:13
#YUVCY0P2V|EVAL01|9|12|2|5|1|7:3:1:13,6:2:0:13
#QUJLUR02G|UNSTOPPABLE ADI|10|12|2|6|6|39:3:3:9,40:3:3:9
#YVCJC0VCQ|Marrow|11|12|2|4|4|10:3:3:12,9:1:1:12
#L90UYRRJQ|SHAYAN|12|11|2|6|6|35:3:3:9,36:3:3:9
#R22Q89CCU|Stevie Wonder|13|11|2|6|6|13:3:3:11,12:3:3:11
#GYQR220P0|pablo|14|11|2|6|6|14:3:3:11,18:3:3:10
#R0RV2P0U0|Pharah|15|11|0|0|0|
#GJ20RJ8RP|arius67'|16|11|2|5|4|9:3:2:12,6:2:2:13
#GPV2CGGYC|TheSlayer|17|11|2|6|6|17:3:3:11,16:3:3:11
#GVYJULUQC|Vortex|18|11|2|0|0|3:0:0:15,7:0:0:13
#L90U8YRUY|Gary|19|11|0|0|0|
#GV80Y9L0Y|studkiller|20|11|2|6|6|11:3:3:12,20:3:3:10
#GQQ0Q8QRR|spectazen|21|11|2|6|2|25:3:1:10,34:3:1:10
#LVQ2CYUQQ|Johnlolpop|22|11|0|0|0|
#PGY2202Y9|Rampage|23|11|2|6|6|21:3:3:10,23:3:3:10
#QJY9VGQPQ|skull kid|24|11|2|6|6|19:3:3:10,22:3:3:10
#LVJ8PQ2L8|Dashinaw|25|10|2|4|2|34:1:1:10,38:3:1:9
#GVP9LUJYV|Lorenzone31|26|10|2|6|6|26:3:3:10,28:3:3:10
#GV9LYVQCG|TyrantLeo|27|10|2|6|6|27:3:3:10,33:3:3:10
#GU8Y8Q2Y2|Lupe|28|10|1|3|3|29:3:3:10
#R2GPPJ220|das|29|10|2|6|6|31:3:3:10,30:3:3:10
#98VGCVCCC|Tretor|30|10|0|0|0|
#GCV0RJPGC|jesuscrisp|31|11|2|6|6|15:3:3:11,24:3:3:10
#QUQ0RUG29|rinz|32|10|1|3|3|32:3:3:10
#GQPPPGY9Y|KENNN|33|10|0|0|0|
#GL98VJQ8R|blackgamerxx5|34|10|2|4|3|34:2:1:10,25:2:2:10
#GUYQCJCQL|icyace|35|10|0|0|0|
#GCJRURP22|vishnu _voice|36|10|0|0|0|
#GR9UUYR2Q|bread|37|10|1|0|0|6:0:0:13
#QJL9ULYY0|high|38|9|2|5|5|37:3:3:9,38:2:2:9
#GVQVY9YP0|123iam a j w|39|9|0|0|0|
#R2YQJJ2VV|hog rider 23|40|9|0|0|0|
""", False, False),

("263021942","2/13/26","busted rubbers","35v35","""
#GQJUGLQRQ|stage6yo|1|15|2|6|2|4:3:1:13,5:3:1:13
#Y0UUGPRRU|Americanpatriot|2|15|2|6|6|2:3:3:14,3:3:3:14
#QG8GCGYGV|Luke|3|16|0|0|0|
#QP0CU0UC8|stage5yo|4|12|2|3|0|1:0:0:18,35:3:0:10
#8J2V8998|DE1|5|12|2|4|0|9:2:0:12,7:2:0:12
#Q2RR2UV0U|naman the pro|6|12|0|0|0|
#8L9J0R2QJ|SWAGMUFFIN90|7|12|2|6|2|9:3:1:12,7:3:1:12
#PGLV2YQC|Kizaru|8|12|1|3|3|8:3:3:12
#GPG8GJ0JL|Tenakazi00|9|12|2|5|3|6:3:3:12,5:2:0:13
#YUVCY0P2V|EVAL01|10|12|2|6|6|27:3:3:10,28:3:3:10
#QUJLUR02G|UNSTOPPABLE ADI|11|12|2|5|5|11:3:3:12,7:2:2:12
#LQV9GC92J|Quan|12|11|0|0|0|
#YVCJC0VCQ|Marrow|13|12|2|6|6|12:3:3:12,14:3:3:12
#QJU0CL02C|KRISH|14|12|0|0|0|
#L90UYRRJQ|SHAYAN|15|11|2|5|5|9:2:2:12,10:3:3:12
#R22Q89CCU|Stevie Wonder|16|11|2|6|6|16:3:3:12,15:3:3:12
#GYQR220P0|pablo|17|11|2|6|6|17:3:3:11,24:3:3:11
#R0RV2P0U0|Pharah|18|11|2|6|6|18:3:3:12,19:3:3:11
#GJ20RJ8RP|arius67'|19|11|2|4|4|4:2:2:13,5:2:2:13
#GJRQ82229|stephen|20|11|0|0|0|
#GPV2CGGYC|TheSlayer|21|11|2|6|6|21:3:3:11,20:3:3:11
#L90U8YRUY|Gary|22|11|2|6|4|26:3:3:11,29:3:1:11
#GV80Y9L0Y|studkiller|23|11|2|6|6|23:3:3:11,13:3:3:12
#GVYJULUQC|Vortex|24|11|2|6|6|25:3:3:11,22:3:3:11
#PGY2202Y9|Rampage|25|11|1|3|3|30:3:3:10
#GVP9LUJYV|Lorenzone31|26|10|0|0|0|
#GU8Y8Q2Y2|Lupe|27|10|2|0|0|5:0:0:13,1:0:0:18
#GV9LYVQCG|TyrantLeo|28|10|1|3|3|35:3:3:10
#R2GPPJ220|das|29|10|2|5|5|29:2:2:11,32:3:3:10
#98VGCVCCC|Tretor|30|10|1|3|0|24:3:0:11
#QUQ0RUG29|rinz|31|10|1|3|3|31:3:3:11
#GL98VJQ8R|blackgamerxx5|32|10|2|6|6|33:3:3:10,34:3:3:10
#GCJRURP22|vishnu _voice|33|10|1|1|0|18:1:0:12
#GUYQCJCQL|icyace|34|9|1|3|0|24:3:0:11
#GR9UUYR2Q|bread|35|10|0|0|0|
""", False, False),

("262763236","2/11/26","R D X. _ .BoYs","40v40","""
#GQJUGLQRQ|stage6yo|1|15|2|3|3|1:2:2:16,2:1:1:16
#Y0UUGPRRU|Americanpatriot|2|15|2|5|5|3:3:3:17,4:2:2:15
#QG8GCGYGV|Luke|3|16|1|3|3|37:3:3:9
#QP0CU0UC8|stage5yo|4|12|1|1|0|5:1:0:14
#GJLRURGC2|Cole|5|12|0|0|0|
#8J2V8998|DE1|6|12|2|3|1|7:3:1:12,5:0:0:14
#Q2RR2UV0U|naman the pro|7|12|1|0|0|7:0:0:12
#8L9J0R2QJ|SWAGMUFFIN90|8|12|1|3|1|31:3:1:10
#PGLV2YQC|Kizaru|9|12|1|3|3|9:3:3:12
#GPG8GJ0JL|Tenakazi00|10|12|2|6|6|8:3:3:13,6:3:3:14
#QUJLUR02G|UNSTOPPABLE ADI|11|12|2|6|6|11:3:3:12,10:3:3:13
#QJU0CL02C|KRISH|12|11|2|4|4|12:1:1:12,28:3:3:10
#L90UYRRJQ|SHAYAN|13|11|2|5|5|14:3:3:11,13:2:2:12
#R22Q89CCU|Stevie Wonder|14|11|2|6|4|13:3:1:12,15:3:3:11
#GYQR220P0|pablo|15|11|2|5|5|17:2:2:11,18:3:3:11
#YUVCY0P2V|EVAL01|16|11|2|6|5|16:3:3:11,12:3:2:12
#R0RV2P0U0|Pharah|17|11|2|6|6|20:3:3:11,23:3:3:10
#GPU98288J|[~_~]|18|11|0|0|0|
#GJRQ82229|stephen|19|11|2|3|3|7:2:2:12,5:1:1:14
#GQQ0Q8QRR|spectazen|20|11|0|0|0|
#GV80Y9L0Y|studkiller|21|11|2|6|6|21:3:3:11,22:3:3:11
#GVYJULUQC|Vortex|22|11|2|6|4|19:3:3:11,17:3:1:11
#PGY2202Y9|Rampage|23|11|2|6|6|24:3:3:10,25:3:3:10
#LVJ8PQ2L8|Dashinaw|24|10|0|0|0|
#GVP9LUJYV|Lorenzone31|25|10|2|6|5|26:3:2:10,32:3:3:10
#GU8Y8Q2Y2|Lupe|26|10|2|4|4|26:1:1:10,33:3:3:10
#GV9LYVQCG|TyrantLeo|27|10|2|6|5|27:3:3:10,38:3:2:9
#R2GPPJ220|das|28|10|2|6|6|29:3:3:10,30:3:3:10
#98VGCVCCC|Tretor|29|10|2|6|1|40:3:1:9,28:3:0:10
#GCV0RJPGC|jesuscrisp|30|10|0|0|0|
#QUQ0RUG29|rinz|31|10|2|5|3|31:2:2:10,35:3:1:9
#GQPPPGY9Y|KENNN|32|10|0|0|0|
#GCJRURP22|vishnu _voice|33|10|1|3|0|38:3:0:9
#QJL9ULYY0|high|34|9|0|0|0|
#GUYQCJCQL|icyace|35|9|2|6|2|34:3:1:9,39:3:1:10
#GVQVY9YP0|123iam a j w|36|9|0|0|0|
#GL98VJQ8R|blackgamerxx5|37|9|2|5|5|34:2:2:9,36:3:3:9
#GR9UUYR2Q|bread|38|9|2|4|3|35:2:2:9,39:2:1:10
#R2YQJJ2VV|hog rider 23|39|9|2|3|2|38:1:1:9,40:2:1:9
#GJ2U2VG28|dragon slayer23|40|8|2|2|2|40:1:1:9,39:1:1:10
""", False, False),

("8GJLRCP0V","2/9/26","The RED✨","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|3|3|1:3:3:16
#Y0UUGPRRU|Americanpatriot|2|15|1|3|3|2:3:3:16
#QP0CU0UC8|stage5yo|3|12|1|3|3|3:3:3:16
#GJLRURGC2|Cole|4|12|1|3|3|4:3:3:16
#8J2V8998|DE1|5|12|1|3|3|5:3:3:16
#8L9J0R2QJ|SWAGMUFFIN90|6|12|1|3|3|6:3:3:16
#PGLV2YQC|Kizaru|7|12|1|3|3|7:3:3:16
#QV080U8UU|DARTH BARBARIAN|8|12|0|0|0|
#8PPVC8CQQ|Pekka.Fan|9|12|0|0|0|
#9CJUQ9YYJ|THE DAREGUN|10|11|0|0|0|
#L90UYRRJQ|SHAYAN|11|11|0|0|0|
#2VLJRL82G|werhvj|12|11|1|1|1|30:1:1:16
#R22Q89CCU|Stevie Wonder|13|11|1|3|3|13:3:3:16
#YUVCY0P2V|EVAL01|14|11|1|3|3|14:3:3:16
#R0RV2P0U0|Pharah|15|11|1|1|0|17:1:0:16
#GQQ0Q8QRR|spectazen|16|11|1|3|3|16:3:3:16
#GVYJULUQC|Vortex|17|11|1|2|2|17:2:2:16
#PGY2202Y9|Rampage|18|11|1|2|2|18:2:2:16
#GRJCLCC08|Anth0219|19|10|0|0|0|
#LVJ8PQ2L8|Dashinaw|20|10|1|2|2|20:2:2:16
#GVP9LUJYV|Lorenzone31|21|10|1|1|1|21:1:1:16
#GU8Y8Q2Y2|Lupe|22|10|1|1|1|22:1:1:16
#GV9LYVQCG|TyrantLeo|23|10|1|3|3|23:3:3:16
#R2GPPJ220|das|24|10|1|3|3|24:3:3:16
#98VGCVCCC|Tretor|25|10|1|2|2|26:2:2:15
#R2L999G9P|Broken|26|10|1|2|2|25:2:2:15
#QUQ0RUG29|rinz|27|10|1|1|1|27:1:1:15
#GQPPPGY9Y|KENNN|28|10|1|1|1|9:1:1:16
#GUYQCJCQL|icyace|29|9|1|1|1|28:1:1:15
#GL98VJQ8R|blackgamerxx5|30|9|1|0|0|29:0:0:15
""", False, True),

("8GJPY8YVC","2/8/26","REB☯RN EMPIRES","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|2|2|5:2:2:15
#Y0UUGPRRU|Americanpatriot|2|15|1|3|3|8:3:3:15
#QP0CU0UC8|stage5yo|3|12|1|1|1|12:1:1:14
#GJLRURGC2|Cole|4|12|1|3|3|6:3:3:16
#8J2V8998|DE1|5|12|1|3|3|19:3:3:12
#8L9J0R2QJ|SWAGMUFFIN90|6|12|1|3|3|21:3:3:12
#PGLV2YQC|Kizaru|7|12|1|2|2|7:2:2:14
#QV080U8UU|DARTH BARBARIAN|8|12|0|0|0|
#8PPVC8CQQ|Pekka.Fan|9|12|0|0|0|
#9CJUQ9YYJ|THE DAREGUN|10|11|0|0|0|
#L90UYRRJQ|SHAYAN|11|11|1|2|2|20:2:2:12
#2VLJRL82G|werhvj|12|11|1|3|3|30:3:3:11
#R22Q89CCU|Stevie Wonder|13|11|1|2|2|13:2:2:14
#YUVCY0P2V|EVAL01|14|11|1|2|2|14:2:2:13
#R0RV2P0U0|Pharah|15|11|1|3|3|15:3:3:15
#GQQ0Q8QRR|spectazen|16|11|1|3|3|16:3:3:15
#GVYJULUQC|Vortex|17|11|1|1|1|17:1:1:13
#PGY2202Y9|Rampage|18|11|1|3|2|22:3:2:12
#GRJCLCC08|Anth0219|19|10|0|0|0|
#LVJ8PQ2L8|Dashinaw|20|10|1|3|3|23:3:3:11
#GVP9LUJYV|Lorenzone31|21|10|1|3|3|24:3:3:11
#GU8Y8Q2Y2|Lupe|22|10|1|1|1|22:1:1:12
#GV9LYVQCG|TyrantLeo|23|10|1|3|3|27:3:3:11
#R2GPPJ220|das|24|10|1|3|3|25:3:3:11
#98VGCVCCC|Tretor|25|10|1|3|3|26:3:3:11
#R2L999G9P|Broken|26|10|0|0|0|
#QUQ0RUG29|rinz|27|10|0|0|0|
#GQPPPGY9Y|KENNN|28|10|0|0|0|
#GUYQCJCQL|icyace|29|9|1|3|3|28:3:3:11
#GL98VJQ8R|blackgamerxx5|30|9|1|2|2|29:2:2:11
""", False, True),

("8GJ2CJLGV","2/7/26","ONE FAMILY","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|3|3|28:3:3:7
#Y0UUGPRRU|Americanpatriot|2|15|1|2|2|5:2:2:15
#QP0CU0UC8|stage5yo|3|12|1|3|3|9:3:3:9
#GJLRURGC2|Cole|4|12|1|3|3|10:3:3:9
#8J2V8998|DE1|5|12|1|3|3|12:3:3:9
#8L9J0R2QJ|SWAGMUFFIN90|6|12|1|3|3|19:3:3:8
#PGLV2YQC|Kizaru|7|12|1|3|3|14:3:3:8
#QV080U8UU|DARTH BARBARIAN|8|12|0|0|0|
#8PPVC8CQQ|Pekka.Fan|9|12|0|0|0|
#9CJUQ9YYJ|THE DAREGUN|10|11|0|0|0|
#L90UYRRJQ|SHAYAN|11|11|1|3|3|6:3:3:11
#2VLJRL82G|werhvj|12|11|0|0|0|
#R22Q89CCU|Stevie Wonder|13|11|1|3|3|13:3:3:9
#YUVCY0P2V|EVAL01|14|11|1|3|3|7:3:3:10
#R0RV2P0U0|Pharah|15|11|1|3|3|15:3:3:8
#GQQ0Q8QRR|spectazen|16|11|1|3|3|16:3:3:8
#GVYJULUQC|Vortex|17|11|1|3|3|17:3:3:8
#PGY2202Y9|Rampage|18|11|1|3|3|30:3:3:6
#GRJCLCC08|Anth0219|19|10|1|3|3|11:3:3:10
#LVJ8PQ2L8|Dashinaw|20|10|1|3|3|20:3:3:7
#GVP9LUJYV|Lorenzone31|21|10|1|3|3|29:3:3:6
#GU8Y8Q2Y2|Lupe|22|10|1|3|3|22:3:3:7
#GV9LYVQCG|TyrantLeo|23|10|1|3|3|23:3:3:7
#R2GPPJ220|das|24|10|1|3|3|24:3:3:7
#98VGCVCCC|Tretor|25|10|1|3|3|26:3:3:7
#R2L999G9P|Broken|26|10|1|3|3|18:3:3:9
#QUQ0RUG29|rinz|27|10|1|3|3|27:3:3:7
#GQPPPGY9Y|KENNN|28|10|1|3|3|8:3:3:9
#GUYQCJCQL|icyace|29|9|1|3|3|21:3:3:7
#GL98VJQ8R|blackgamerxx5|30|9|1|3|3|25:3:3:7
""", False, True),

("8GRVLY9G2","2/6/26","FIRE_FOX","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|1|1|2:1:1:16
#Y0UUGPRRU|Americanpatriot|2|15|1|3|3|4:3:3:15
#QP0CU0UC8|stage5yo|3|12|1|2|2|7:2:2:13
#GJLRURGC2|Cole|4|12|1|2|2|5:2:2:14
#8J2V8998|DE1|5|12|1|3|3|11:3:3:12
#8L9J0R2QJ|SWAGMUFFIN90|6|12|0|0|0|
#PGLV2YQC|Kizaru|7|12|1|2|2|8:2:2:13
#QV080U8UU|DARTH BARBARIAN|8|12|0|0|0|
#8PPVC8CQQ|Pekka.Fan|9|12|1|1|1|10:1:1:12
#9CJUQ9YYJ|THE DAREGUN|10|11|0|0|0|
#L90UYRRJQ|SHAYAN|11|11|1|3|3|15:3:3:11
#2VLJRL82G|werhvj|12|11|0|0|0|
#R22Q89CCU|Stevie Wonder|13|11|1|3|3|13:3:3:12
#YUVCY0P2V|EVAL01|14|11|1|3|3|14:3:3:12
#R0RV2P0U0|Pharah|15|11|1|3|3|18:3:3:10
#GQQ0Q8QRR|spectazen|16|11|1|3|3|16:3:3:12
#PGY2202Y9|Rampage|17|11|1|3|3|26:3:3:8
#GRJCLCC08|Anth0219|18|10|1|3|3|17:3:3:11
#GVYJULUQC|Vortex|19|11|1|3|3|19:3:3:11
#LVJ8PQ2L8|Dashinaw|20|10|1|3|3|20:3:3:10
#GVP9LUJYV|Lorenzone31|21|10|1|3|3|28:3:3:8
#GU8Y8Q2Y2|Lupe|22|10|1|3|3|22:3:3:9
#GV9LYVQCG|TyrantLeo|23|10|1|3|3|23:3:3:9
#R2GPPJ220|das|24|10|1|3|3|24:3:3:8
#98VGCVCCC|Tretor|25|10|0|0|0|
#R2L999G9P|Broken|26|10|0|0|0|
#QUQ0RUG29|rinz|27|10|1|3|3|27:3:3:8
#GQPPPGY9Y|KENNN|28|10|1|3|3|21:3:3:10
#GUYQCJCQL|icyace|29|9|0|0|0|
#GL98VJQ8R|blackgamerxx5|30|9|1|3|3|25:3:3:8
""", False, True),

("8GRJV2PVQ","2/5/26","Req&leave","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|3|3|3:3:3:13
#Y0UUGPRRU|Americanpatriot|2|15|1|3|3|2:3:3:15
#QP0CU0UC8|stage5yo|3|12|1|3|3|8:3:3:12
#GJLRURGC2|Cole|4|12|1|3|3|6:3:3:12
#8J2V8998|DE1|5|12|1|3|3|5:3:3:12
#8L9J0R2QJ|SWAGMUFFIN90|6|12|1|3|3|20:3:3:9
#PGLV2YQC|Kizaru|7|12|1|3|3|7:3:3:12
#QV080U8UU|DARTH BARBARIAN|8|12|0|0|0|
#9CJUQ9YYJ|THE DAREGUN|9|11|0|0|0|
#L90UYRRJQ|SHAYAN|10|11|1|3|3|9:3:3:12
#2VLJRL82G|werhvj|11|11|1|3|3|18:3:3:9
#R22Q89CCU|Stevie Wonder|12|11|1|3|3|11:3:3:10
#YUVCY0P2V|EVAL01|13|11|1|3|3|12:3:3:10
#R0RV2P0U0|Pharah|14|11|1|3|3|14:3:3:10
#8PPVC8CQQ|Pekka.Fan|15|12|1|3|3|13:3:3:10
#GQQ0Q8QRR|spectazen|16|11|1|3|3|16:3:3:10
#PGY2202Y9|Rampage|17|11|1|3|3|10:3:3:11
#GRJCLCC08|Anth0219|18|10|1|3|3|15:3:3:11
#GVYJULUQC|Vortex|19|10|1|3|3|19:3:3:9
#LVJ8PQ2L8|Dashinaw|20|10|1|3|3|17:3:3:10
#GVP9LUJYV|Lorenzone31|21|10|1|3|3|21:3:3:9
#GU8Y8Q2Y2|Lupe|22|10|1|3|3|22:3:3:9
#R2GPPJ220|das|23|10|1|3|3|23:3:3:9
#GV9LYVQCG|TyrantLeo|24|10|1|3|3|24:3:3:9
#98VGCVCCC|Tretor|25|10|1|3|3|25:3:3:8
#R2L999G9P|Broken|26|10|0|0|0|
#QUQ0RUG29|rinz|27|10|1|3|3|27:3:3:8
#GQPPPGY9Y|KENNN|28|10|1|3|3|26:3:3:8
#GUYQCJCQL|icyace|29|9|1|3|3|29:3:3:4
#GL98VJQ8R|blackgamerxx5|30|9|1|3|3|30:3:3:3
""", False, True),

("8GRGG9Q29","2/4/26","Blaze Hawks","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|3|3|3:3:3:11
#Y0UUGPRRU|Americanpatriot|2|15|1|3|3|2:3:3:11
#QP0CU0UC8|stage5yo|3|12|1|3|3|8:3:3:10
#GJLRURGC2|Cole|4|12|1|3|3|4:3:3:11
#8J2V8998|DE1|5|12|1|3|3|5:3:3:11
#8L9J0R2QJ|SWAGMUFFIN90|6|12|1|3|3|6:3:3:11
#PGLV2YQC|Kizaru|7|12|1|3|3|7:3:3:10
#QV080U8UU|DARTH BARBARIAN|8|12|0|0|0|
#9CJUQ9YYJ|THE DAREGUN|9|11|0|0|0|
#L90UYRRJQ|SHAYAN|10|11|1|3|3|1:3:3:11
#2VLJRL82G|werhvj|11|11|0|0|0|
#R22Q89CCU|Stevie Wonder|12|11|1|3|3|12:3:3:10
#YUVCY0P2V|EVAL01|13|11|1|3|3|13:3:3:10
#R0RV2P0U0|Pharah|14|11|1|3|3|14:3:3:10
#8PPVC8CQQ|Pekka.Fan|15|11|1|1|1|15:1:1:11
#GQQ0Q8QRR|spectazen|16|11|1|3|3|16:3:3:10
#GRJCLCC08|Anth0219|17|10|1|3|3|22:3:3:10
#PGY2202Y9|Rampage|18|11|1|3|3|10:3:3:10
#GVYJULUQC|Vortex|19|10|1|3|3|19:3:3:10
#LVJ8PQ2L8|Dashinaw|20|10|1|3|3|21:3:3:10
#GVP9LUJYV|Lorenzone31|21|10|1|3|3|20:3:3:10
#GU8Y8Q2Y2|Lupe|22|10|1|3|3|17:3:3:10
#GV9LYVQCG|TyrantLeo|23|10|1|3|3|23:3:3:10
#R2GPPJ220|das|24|10|1|3|3|24:3:3:10
#98VGCVCCC|Tretor|25|10|0|0|0|
#R2L999G9P|Broken|26|10|1|3|3|28:3:3:10
#GQPPPGY9Y|KENNN|27|10|1|1|1|18:1:1:11
#QUQ0RUG29|rinz|28|10|1|3|3|27:3:3:10
#GUYQCJCQL|icyace|29|9|0|0|0|
#GL98VJQ8R|blackgamerxx5|30|9|1|3|3|30:3:3:10
""", False, True),

("8GRLVCCUR","2/3/26","harten","30v30","""
#GQJUGLQRQ|stage6yo|1|15|1|3|3|3:3:3:13
#Y0UUGPRRU|Americanpatriot|2|15|1|3|3|2:3:3:14
#QP0CU0UC8|stage5yo|3|12|1|3|3|6:3:3:10
#GJLRURGC2|Cole|4|12|1|3|3|11:3:3:9
#8J2V8998|DE1|5|12|1|3|2|4:3:2:11
#8L9J0R2QJ|SWAGMUFFIN90|6|12|1|3|3|17:3:3:8
#PGLV2YQC|Kizaru|7|12|1|3|3|7:3:3:10
#QV080U8UU|DARTH BARBARIAN|8|12|0|0|0|
#9CJUQ9YYJ|THE DAREGUN|9|11|0|0|0|
#L90UYRRJQ|SHAYAN|10|11|1|3|3|5:3:3:11
#2VLJRL82G|werhvj|11|11|1|1|1|4:1:1:11
#R22Q89CCU|Stevie Wonder|12|11|1|3|3|12:3:3:9
#YUVCY0P2V|EVAL01|13|11|1|3|3|13:3:3:9
#R0RV2P0U0|Pharah|14|11|1|3|3|14:3:3:9
#8PPVC8CQQ|Pekka.Fan|15|11|1|3|0|9:3:0:9
#GQQ0Q8QRR|spectazen|16|11|1|3|3|16:3:3:9
#GRJCLCC08|Anth0219|17|10|0|0|0|
#PGY2202Y9|Rampage|18|10|1|3|3|22:3:3:7
#GVYJULUQC|Vortex|19|10|1|3|3|19:3:3:8
#LVJ8PQ2L8|Dashinaw|20|10|1|3|3|8:3:3:10
#GU8Y8Q2Y2|Lupe|21|10|1|3|3|21:3:3:7
#R2GPPJ220|das|22|10|1|3|3|9:3:3:9
#GV9LYVQCG|TyrantLeo|23|10|1|3|3|23:3:3:8
#GVP9LUJYV|Lorenzone31|24|10|1|3|3|24:3:3:7
#98VGCVCCC|Tretor|25|10|1|3|3|18:3:3:8
#R2L999G9P|Broken|26|10|0|0|0|
#QUQ0RUG29|rinz|27|10|1|3|3|15:3:3:9
#GQPPPGY9Y|KENNN|28|10|0|0|0|
#GUYQCJCQL|icyace|29|9|1|3|3|20:3:3:7
#GL98VJQ8R|blackgamerxx5|30|9|1|1|1|10:1:1:9
""", False, True),

("262189798","1/31/26","DWARD ATTACK","35v35","""
#GQJUGLQRQ|stage6yo|1|15|2|4|4|2:3:3:16,1:1:1:17
#P8QPYRJQG|athul|2|13|2|6|5|4:3:3:12,9:3:2:11
#8J2V8998|DE1|3|12|2|3|3|3:3:3:13,1:0:0:17
#8L9J0R2QJ|SWAGMUFFIN90|4|12|1|3|2|23:3:2:10
#QV080U8UU|DARTH BARBARIAN|5|12|2|3|3|9:1:1:11,10:2:2:11
#PGLV2YQC|Kizaru|6|11|2|5|3|11:2:2:11,16:3:1:10
#L90UYRRJQ|SHAYAN|7|11|2|6|6|5:3:3:12,6:3:3:13
#R22Q89CCU|Stevie Wonder|8|11|2|6|5|8:3:2:12,7:3:3:12
#GPQCVR88V|KingBob|9|11|0|0|0|
#YUVCY0P2V|EVAL01|10|11|2|6|4|12:3:3:11,11:3:1:11
#R0RV2P0U0|Pharah|11|11|2|6|2|10:3:1:11,20:3:1:10
#GQQ0Q8QRR|spectazen|12|11|2|6|6|22:3:3:10,25:3:3:9
#GRJCLCC08|Anth0219|13|10|0|0|0|
#PGY2202Y9|Rampage|14|10|2|6|6|13:3:3:10,14:3:3:10
#GVYJULUQC|Vortex|15|10|2|5|5|20:2:2:10,15:3:3:10
#LVJ8PQ2L8|Dashinaw|16|10|2|3|3|16:2:2:10,23:1:1:10
#R2GPPJ220|das|17|10|2|4|4|8:1:1:12,21:3:3:10
#GU8Y8Q2Y2|Lupe|18|10|2|5|2|26:3:0:9,27:2:2:9
#GVP9LUJYV|Lorenzone31|19|10|2|6|6|19:3:3:10,17:3:3:10
#98VGCVCCC|Tretor|20|10|1|1|0|23:1:0:10
#GQPPPGY9Y|KENNN|21|10|2|2|0|23:1:0:10,27:1:0:9
#QUQ0RUG29|rinz|22|10|2|6|6|24:3:3:10,18:3:3:10
#GCJRURP22|vishnu _voice|23|10|0|0|0|
#R2L999G9P|Broken|24|9|2|3|0|27:2:0:9,23:1:0:10
#QJL9ULYY0|high|25|9|2|6|6|28:3:3:9,30:3:3:9
#GUYQCJCQL|icyace|26|9|1|3|1|34:3:1:8
#GL98VJQ8R|blackgamerxx5|27|9|2|6|6|29:3:3:9,26:3:3:9
#GR9UUYR2Q|bread|28|9|2|6|5|33:3:2:8,32:3:3:9
#GVQVY9YP0|123iam a j w|29|9|0|0|0|
#GUG9L9CGG|ragnorok2|30|9|0|0|0|
#R2YQJJ2VV|hog rider 23|31|8|2|4|3|31:3:3:9,33:1:0:8
#GVGGY20C8|OTAAL|32|8|2|3|3|33:1:1:8,34:2:2:8
#GJ2U2VG28|dragon slayer23|33|8|2|3|3|35:3:3:8,34:0:0:8
#GLP2U9U92|Hoseyah420|34|7|0|0|0|
#LVC2R8RPQ|SHAYAN FAROOQ|35|6|0|0|0|
""", False, False),

("261847187","1/28/26","Новичок","35v35","""
#GQJUGLQRQ|stage6yo|1|14|2|5|5|1:2:2:16,2:3:3:17
#P8QPYRJQG|athul|2|13|2|4|4|5:3:3:12,3:1:1:13
#8J2V8998|DE1|3|12|2|5|3|4:3:2:13,3:2:1:13
#8L9J0R2QJ|SWAGMUFFIN90|4|12|1|1|0|3:1:0:13
#QV080U8UU|DARTH BARBARIAN|5|12|2|6|6|7:3:3:12,8:3:3:11
#L90UYRRJQ|SHAYAN|6|11|2|4|4|6:3:3:11,4:1:1:13
#R22Q89CCU|Stevie Wonder|7|11|2|6|2|9:3:1:11,21:3:1:9
#R0RV2P0U0|Pharah|8|11|2|4|0|3:1:0:13,8:3:0:11
#GQQ0Q8QRR|spectazen|9|11|2|6|5|24:3:2:8,25:3:3:8
#GRJCLCC08|Anth0219|10|10|2|3|3|9:1:1:11,10:2:2:10
#PGY2202Y9|Rampage|11|10|2|1|0|3:1:0:13,2:0:0:17
#GVYJULUQC|Vortex|12|10|2|5|2|10:3:1:10,9:2:1:11
#LVJ8PQ2L8|Dashinaw|13|10|2|4|4|14:1:1:9,34:3:3:9
#GV9LYVQCG|TyrantLeo|14|10|1|3|3|13:3:3:10
#GU8Y8Q2Y2|Lupe|15|10|2|6|5|20:3:2:9,19:3:3:9
#GVP9LUJYV|Lorenzone31|16|10|1|0|0|2:0:0:17
#98VGCVCCC|Tretor|17|10|1|3|3|26:3:3:8
#GCJRURP22|vishnu _voice|18|10|2|6|2|18:3:1:9,22:3:1:9
#R2GPPJ220|das|19|9|2|6|6|16:3:3:10,12:3:3:10
#R2L999G9P|Broken|20|9|0|0|0|
#QJL9ULYY0|high|21|9|2|3|0|20:3:0:9,2:0:0:17
#QUQ0RUG29|rinz|22|9|2|4|4|15:3:3:10,20:1:1:9
#GL98VJQ8R|blackgamerxx5|23|9|2|5|5|23:3:3:8,18:2:2:9
#GQPPPGY9Y|KENNN|24|10|2|6|5|11:3:3:10,14:3:2:9
#GUYQCJCQL|icyace|25|9|0|0|0|
#GR9UUYR2Q|bread|26|9|2|4|4|27:3:3:9,24:1:1:8
#GVQVY9YP0|123iam a j w|27|9|2|4|4|21:2:2:9,22:2:2:9
#GCYJQ9LLC|coolfloper|28|9|0|0|0|
#GUG9L9CGG|ragnorok2|29|9|2|6|6|29:3:3:9,28:3:3:8
#GRLY8RP8P|Al-Bari|30|9|0|0|0|
#GUCYLJC0G|ak|31|8|0|0|0|
#R2YQJJ2VV|hog rider 23|32|8|2|6|6|32:3:3:7,33:3:3:7
#GJU0JLGPJ|ragnorok|33|8|0|0|0|
#GLP2U9U92|Hoseyah420|34|7|2|6|3|34:3:0:7,35:3:3:6
#GVGGY20C8|OTAAL|35|7|2|6|6|31:3:3:8,30:3:3:9
""", False, False),

("261596216","1/26/26","FLoReS FamiLY","25v25","""
#GQJUGLQRQ|stage6yo|1|14|2|4|4|2:2:2:15,1:2:2:15
#QJQGQQ000|Buzz|2|13|0|0|0|
#8J2V8998|DE1|3|12|2|4|3|4:3:3:12,2:1:0:15
#8L9J0R2QJ|SWAGMUFFIN90|4|12|2|6|2|5:3:2:12,3:3:0:12
#QV9YYYPC2|yeah it's Big J|5|11|0|0|0|
#R0RV2P0U0|Pharah|6|11|2|6|6|6:3:3:12,7:3:3:11
#GQQ0Q8QRR|spectazen|7|11|2|6|2|8:3:1:10,22:3:1:8
#PGY2202Y9|Rampage|8|10|2|5|5|8:2:2:10,12:3:3:9
#GVYJULUQC|Vortex|9|10|2|6|4|14:3:1:9,18:3:3:9
#GUC8829RR|BuzzBuzzBuzz|10|10|0|0|0|
#GVP9LUJYV|Lorenzone31|11|10|2|5|3|9:3:3:10,8:2:0:10
#R2GPPJ220|das|12|9|2|6|6|10:3:3:9,11:3:3:9
#98VGCVCCC|Tretor|13|9|2|6|0|13:3:0:9,6:3:0:12
#GU8Y8Q2Y2|Lupe|14|10|2|6|6|13:3:3:9,19:3:3:9
#R2L999G9P|Broken|15|9|2|6|2|20:3:1:8,21:3:1:9
#R2YPVGPQL|BuzzerA|16|9|0|0|0|
#GY8UPC9QL|BuzzerB|17|9|0|0|0|
#QUQ0RUG29|rinz|18|9|2|5|5|14:2:2:9,3:3:3:9
#GL98VJQ8R|blackgamerxx5|19|9|2|6|6|15:3:3:9,16:3:3:9
#GUYQCJCQL|icyace|20|9|2|6|0|13:3:0:9,12:3:0:9
#GR9UUYR2Q|bread|21|9|2|1|1|5:1:1:12,3:0:0:12
#R2YQJJ2VV|hog rider 23|22|8|2|4|4|22:2:2:8,20:2:2:8
#GLP2U9U92|Hoseyah420|23|7|2|4|4|23:2:2:7,21:2:2:9
#GVGGY20C8|OTAAL|24|7|2|6|4|24:3:3:7,23:3:1:7
#GJ2U2VG28|dragon slayer23|25|7|1|3|3|25:3:3:5
""", False, False),

("261257081","1/23/26","ARGONAUTAS","25v25","""
#GQJUGLQRQ|stage6yo|1|14|2|5|5|2:3:3:15,1:2:2:17
#QJQGQQ000|Buzz|2|13|0|0|0|
#8J2V8998|DE1|3|12|2|6|6|4:3:3:11,3:3:3:12
#8L9J0R2QJ|SWAGMUFFIN90|4|12|2|5|3|5:3:3:11,2:2:0:15
#QV9YYYPC2|yeah it's Big J|5|11|0|0|0|
#R0RV2P0U0|Pharah|6|11|2|6|6|6:3:3:11,7:3:3:11
#GQQ0Q8QRR|spectazen|7|11|2|6|6|8:3:3:10,10:3:3:10
#GRJCLCC08|Anth0219|8|10|0|0|0|
#GUC8829RR|BuzzBuzzBuzz|9|10|0|0|0|
#GVYJULUQC|Vortex|10|10|2|6|3|15:3:2:9,16:3:1:9
#PGY2202Y9|Rampage|11|10|2|6|6|9:3:3:10,13:3:3:9
#GVP9LUJYV|Lorenzone31|12|10|2|6|6|11:3:3:10,14:3:3:9
#R2GPPJ220|das|13|9|2|6|6|22:3:3:9,21:3:3:9
#GU8Y8Q2Y2|Lupe|14|9|2|6|6|20:3:3:9,23:3:3:8
#98VGCVCCC|Tretor|15|9|2|6|0|15:3:0:9,12:3:0:10
#R2YPVGPQL|BuzzerA|16|9|0|0|0|
#R2L999G9P|Broken|17|9|2|5|5|18:3:3:9,16:2:2:9
#GY8UPC9QL|BuzzerB|18|9|0|0|0|
#QUQ0RUG29|rinz|19|9|2|4|4|19:3:3:9,15:1:1:9
#GQPPPGY9Y|KENNN|20|9|0|0|0|
#GL98VJQ8R|blackgamerxx5|21|9|2|5|5|17:2:2:9,12:3:3:10
#GUYQCJCQL|icyace|22|9|2|6|1|17:3:1:9,12:3:0:10
#GR9UUYR2Q|bread|23|9|1|1|0|17:1:0:9
#R2YQJJ2VV|hog rider 23|24|8|2|6|4|25:3:1:8,24:3:3:8
#GJ2U2VG28|dragon slayer23|25|7|1|2|2|25:2:2:8
""", False, False),

("260987034","1/21/26","Sequoia","25v25","""
#GQJUGLQRQ|stage6yo|1|14|2|6|6|2:3:3:13,1:3:3:14
#QJQGQQ000|Buzz|2|13|2|6|6|3:3:3:13,4:3:3:12
#8J2V8998|DE1|3|12|2|6|6|6:3:3:11,5:3:3:12
#8L9J0R2QJ|SWAGMUFFIN90|4|12|2|4|3|7:3:3:11,5:1:0:12
#QV9YYYPC2|yeah it's Big J|5|11|0|0|0|
#GQQ0Q8QRR|spectazen|6|11|2|6|4|18:3:1:9,23:3:3:8
#GRJCLCC08|Anth0219|7|10|2|6|6|21:3:3:8,22:3:3:8
#GUC8829RR|BuzzBuzzBuzz|8|10|0|0|0|
#GVYJULUQC|Vortex|9|10|2|6|4|15:3:3:9,13:3:1:9
#PGY2202Y9|Rampage|10|10|2|6|6|9:3:3:10,8:3:3:11
#GV9LYVQCG|TyrantLeo|11|10|0|0|0|
#GVP9LUJYV|Lorenzone31|12|10|2|6|6|10:3:3:10,14:3:3:9
#R2GPPJ220|das|13|9|2|6|6|12:3:3:9,11:3:3:10
#GU8Y8Q2Y2|Lupe|14|9|2|5|5|16:2:2:9,20:3:3:8
#98VGCVCCC|Tretor|15|9|2|6|3|16:3:1:9,25:3:2:8
#R2YPVGPQL|BuzzerA|16|9|0|0|0|
#QUQ0RUG29|rinz|17|9|2|5|3|19:3:3:9,16:2:0:9
#GQPPPGY9Y|KENNN|18|9|0|0|0|
#GL98VJQ8R|blackgamerxx5|19|9|2|2|2|14:0:0:9,13:2:2:9
#GUYQCJCQL|icyace|20|9|2|6|1|17:3:1:9,10:3:0:10
#GR9UUYR2Q|bread|21|9|2|4|4|17:2:2:9,18:2:2:9
#GVQVY9YP0|123iam a j w|22|8|0|0|0|
#GUG9L9CGG|ragnorok2|23|8|0|0|0|
#R2YQJJ2VV|hog rider 23|24|8|2|4|4|24:3:3:9,25:1:1:8
#GJ2U2VG28|dragon slayer23|25|7|1|0|0|25:0:0:8
""", False, False),

("260625502","1/18/26","bomers sekuat","30v30","""
#GQJUGLQRQ|stage6yo|1|14|2|6|6|1:3:3:13,2:3:3:13
#QJQGQQ000|Buzz|2|13|2|6|6|3:3:3:13,4:3:3:12
#8J2V8998|DE1|3|12|2|6|6|5:3:3:11,6:3:3:11
#8L9J0R2QJ|SWAGMUFFIN90|4|12|2|6|3|7:3:3:11,8:3:0:11
#QV9YYYPC2|yeah it's Big J|5|11|0|0|0|
#GRJCLCC08|Anth0219|6|10|0|0|0|
#GUC8829RR|BuzzBuzzBuzz|7|10|0|0|0|
#GQQ0Q8QRR|spectazen|8|11|1|3|1|8:3:1:11
#GVYJULUQC|Vortex|9|10|2|6|5|23:3:3:8,13:3:2:9
#LVJ8PQ2L8|Dashinaw|10|10|2|6|6|9:3:3:10,14:3:3:9
#GV9LYVQCG|TyrantLeo|11|10|0|0|0|
#GVP9LUJYV|Lorenzone31|12|10|2|6|6|11:3:3:9,12:3:3:9
#R2GPPJ220|das|13|9|2|4|4|15:3:3:9,13:1:1:9
#GU8Y8Q2Y2|Lupe|14|9|2|5|5|10:3:3:10,8:2:2:11
#98VGCVCCC|Tretor|15|9|2|6|0|15:3:0:9,10:3:0:10
#R2YPVGPQL|BuzzerA|16|9|0|0|0|
#GY8UPC9QL|BuzzerB|17|9|0|0|0|
#R2L999G9P|Broken|18|9|2|6|6|18:3:3:9,17:3:3:9
#QJL9ULYY0|high|19|9|2|6|4|24:3:3:8,20:3:1:9
#QUQ0RUG29|rinz|20|9|2|6|6|16:3:3:9,19:3:3:9
#GQPPPGY9Y|KENNN|21|9|0|0|0|
#GUYQCJCQL|icyace|22|9|2|6|0|15:3:0:9,10:3:0:10
#GR9UUYR2Q|bread|23|9|2|3|2|13:1:0:9,20:2:2:9
#GL98VJQ8R|blackgamerxx5|24|9|2|6|6|21:3:3:9,22:3:3:9
#GRLY8RP8P|Al-Bari|25|9|0|0|0|
#GUCYLJC0G|ak|26|8|0|0|0|
#GCYJQ9LLC|coolfloper|27|9|0|0|0|
#R2YQJJ2VV|hog rider 23|28|8|2|6|6|28:3:3:5,25:3:3:9
#GVGGY20C8|OTAAL|29|7|2|6|6|26:3:3:8,27:3:3:7
#GJ2U2VG28|dragon slayer23|30|6|2|6|6|29:3:3:3,30:3:3:3
""", False, False),

("260355242","1/16/26","REVOOADA_011","30v30","""
#GQJUGLQRQ|stage6yo|1|14|2|6|6|2:3:3:13,1:3:3:15
#QJQGQQ000|Buzz|2|13|2|6|6|3:3:3:12,6:3:3:10
#8L9J0R2QJ|SWAGMUFFIN90|3|12|2|5|0|3:2:0:12,4:3:0:12
#8J2V8998|DE1|4|12|2|6|6|5:3:3:11,4:3:3:12
#QV9YYYPC2|yeah it's Big J|5|11|2|6|6|7:3:3:10,8:3:3:10
#GRJCLCC08|Anth0219|6|10|0|0|0|
#GUC8829RR|BuzzBuzzBuzz|7|10|2|6|6|9:3:3:10,10:3:3:11
#GQQ0Q8QRR|spectazen|8|10|0|0|0|
#GVYJULUQC|Vortex|9|10|2|5|5|18:3:3:10,12:2:2:10
#LVJ8PQ2L8|Dashinaw|10|10|2|6|6|14:3:3:10,15:3:3:9
#GVP9LUJYV|Lorenzone31|11|10|2|6|6|13:3:3:10,11:3:3:10
#R0RLQQYQG|Kite~|12|9|2|5|4|16:3:3:9,17:2:1:9
#R2GPPJ220|das|13|9|2|4|4|26:3:3:9,25:1:1:9
#GU8Y8Q2Y2|Lupe|14|9|2|6|6|20:3:3:9,29:3:3:9
#GY8UPC9QL|BuzzerB|15|9|2|6|4|25:3:2:9,22:3:2:9
#R2YPVGPQL|BuzzerA|16|9|2|6|2|17:3:1:9,12:3:1:10
#98VGCVCCC|Tretor|17|9|2|4|0|16:1:0:9,15:3:0:9
#R2L999G9P|Broken|18|9|2|4|4|19:3:3:9,21:1:1:9
#QJL9ULYY0|high|19|9|2|6|5|28:3:2:9,23:3:3:9
#QUQ0RUG29|rinz|20|9|2|4|4|22:1:1:9,24:3:3:9
#GQPPPGY9Y|KENNN|21|9|1|3|3|27:3:3:9
#GUYQCJCQL|icyace|22|9|2|6|2|21:3:2:9,19:3:0:9
#GR9UUYR2Q|bread|23|9|2|2|2|17:1:1:9,28:1:1:9
#GL98VJQ8R|blackgamerxx5|24|9|2|6|0|29:3:0:9,27:3:0:9
#GCJRURP22|vishnu _voice|25|9|2|3|0|7:0:0:10,30:3:0:8
#GRLY8RP8P|Al-Bari|26|9|0|0|0|
#GCYJQ9LLC|coolfloper|27|9|0|0|0|
#GVQVY9YP0|123iam a j w|28|8|0|0|0|
#R2YQJJ2VV|hog rider 23|29|8|2|3|1|30:3:1:8,28:0:0:9
#GVGGY20C8|OTAAL|30|7|2|2|2|30:2:2:8,28:0:0:9
""", False, False),

("260081904","1/14/26","apem berduri","35v35","""
#GQJUGLQRQ|stage6yo|1|14|2|5|5|1:2:2:14,2:3:3:14
#QJQGQQ000|Buzz|2|13|2|5|5|3:2:2:13,5:3:3:11
#8J2V8998|DE1|3|12|2|6|6|4:3:3:12,6:3:3:11
#8L9J0R2QJ|SWAGMUFFIN90|4|12|2|5|0|3:2:0:13,4:3:0:12
#QV9YYYPC2|yeah it's Big J|5|11|2|6|2|8:3:1:10,10:3:1:10
#L90UYRRJQ|SHAYAN|6|11|2|5|5|7:3:3:11,22:2:2:9
#GUULVJCQ8|dylan|7|11|0|0|0|
#GUC8829RR|BuzzBuzzBuzz|8|10|2|5|5|11:3:3:10,8:2:2:10
#GQQ0Q8QRR|spectazen|9|10|2|6|6|15:3:3:9,17:3:3:9
#GVYJULUQC|Vortex|10|10|2|6|6|13:3:3:10,12:3:3:10
#LVJ8PQ2L8|Dashinaw|11|10|2|6|6|28:3:3:9,23:3:3:9
#GV9LYVQCG|TyrantLeo|12|10|0|0|0|
#GRJCLCC08|Anth0219|13|10|2|5|5|9:3:3:10,10:2:2:10
#GVP9LUJYV|Lorenzone31|14|9|1|3|2|30:3:2:8
#R0RLQQYQG|Kite~|15|9|2|6|2|22:3:1:9,27:3:1:9
#R2GPPJ220|das|16|9|2|6|6|16:3:3:9,14:3:3:9
#GU8Y8Q2Y2|Lupe|17|9|2|6|6|35:3:3:5,31:3:3:8
#R2YPVGPQL|BuzzerA|18|9|2|6|6|18:3:3:9,19:3:3:9
#GY8UPC9QL|BuzzerB|19|9|2|6|6|20:3:3:9,21:3:3:9
#98VGCVCCC|Tretor|20|9|2|3|0|4:1:0:12,7:2:0:11
#R2L999G9P|Broken|21|9|2|5|3|26:3:3:9,22:2:0:9
#QJL9ULYY0|high|22|9|2|6|0|32:3:0:8,29:3:0:9
#QUQ0RUG29|rinz|23|9|2|4|0|22:2:0:9,27:2:0:9
#GQPPPGY9Y|KENNN|24|9|2|6|2|33:3:1:8,32:3:1:8
#GUYQCJCQL|icyace|25|9|2|6|6|24:3:3:9,25:3:3:9
#GR9UUYR2Q|bread|26|9|2|4|0|22:2:0:9,27:2:0:9
#GL98VJQ8R|blackgamerxx5|27|9|2|5|5|29:3:3:9,27:2:2:9
#GCJRURP22|vishnu _voice|28|9|0|0|0|
#GRLY8RP8P|Al-Bari|29|9|2|4|4|30:1:1:8,34:3:3:8
#GJU0JLGPJ|ragnorok|30|8|0|0|0|
#GUG9L9CGG|ragnorok2|31|8|0|0|0|
#GCYJQ9LLC|coolfloper|32|9|0|0|0|
#QVCYYLQQJ|nate|33|8|0|0|0|
#R2YQJJ2VV|hog rider 23|34|7|2|3|0|27:0:0:9,34:3:0:8
#GVQVY9YP0|123iam a j w|35|8|2|4|4|33:2:2:8,32:2:2:8
""", False, False),

("259762375","1/12/26","KUCING_COMEL","50v50","""
#GQJUGLQRQ|stage6yo|1|14|2|6|6|2:3:3:14,1:3:3:17
#QJ8PL8909|DUCKY EXTRA|2|15|0|0|0|
#QPPLUJLJG|Francis|3|14|2|4|4|3:1:1:13,4:3:3:13
#QJQGQQ000|Buzz|4|13|2|6|5|3:3:2:13,5:3:3:12
#8J2V8998|DE1|5|12|2|6|5|6:3:3:12,11:3:2:11
#8L9J0R2QJ|SWAGMUFFIN90|6|11|1|0|0|11:0:0:11
#QV080U8UU|DARTH BARBARIAN|7|11|2|3|3|10:2:2:11,7:1:1:12
#QV9YYYPC2|yeah it's Big J|8|11|2|6|1|10:3:1:11,10:3:0:11
#L90UYRRJQ|SHAYAN|9|11|2|3|2|8:2:2:12,10:1:0:11
#GUULVJCQ8|dylan|10|11|0|0|0|
#R0RV2P0U0|Pharah|11|10|2|5|1|14:2:0:10,41:3:1:8
#GUC8829RR|BuzzBuzzBuzz|12|10|2|6|6|13:3:3:10,12:3:3:10
#GQQ0Q8QRR|spectazen|13|10|2|6|5|30:3:3:8,27:3:2:8
#LVJ8PQ2L8|Dashinaw|14|10|2|5|5|15:2:2:9,16:3:3:9
#GV9LYVQCG|TyrantLeo|15|10|0|0|0|
#GRJCLCC08|Anth0219|16|10|1|3|3|21:3:3:9
#GVYJULUQC|Vortex|17|10|2|5|3|14:2:2:10,15:3:1:9
#GVP9LUJYV|Lorenzone31|18|9|2|2|0|14:2:0:10,7:0:0:12
#R0RLQQYQG|Kite~|19|9|2|6|6|18:3:3:9,23:3:3:9
#R2GPPJ220|das|20|9|2|6|2|20:3:0:9,42:3:2:7
#GU8Y8Q2Y2|Lupe|21|9|2|6|6|24:3:3:9,25:3:3:9
#R2YPVGPQL|BuzzerA|22|9|2|4|2|11:1:1:11,17:3:1:9
#GY8UPC9QL|BuzzerB|23|9|2|6|4|31:3:3:8,34:3:1:8
#98VGCVCCC|Tretor|24|9|2|6|4|32:3:3:8,39:3:1:8
#R2L999G9P|Broken|25|9|2|3|2|17:2:2:9,15:1:0:9
#QUQ0RUG29|rinz|26|9|2|6|6|20:3:3:9,45:3:3:6
#GUYQCJCQL|icyace|27|9|1|3|3|26:3:3:8
#QJL9ULYY0|high|28|9|2|6|6|28:3:3:8,19:3:3:9
#GQPPPGY9Y|KENNN|29|9|1|3|3|22:3:3:9
#GL98VJQ8R|blackgamerxx5|30|9|0|0|0|
#GR9UUYR2Q|bread|31|9|2|6|4|49:3:3:6,40:3:1:8
#GCJRURP22|vishnu _voice|32|9|2|5|0|15:2:0:9,20:3:0:9
#PRV20LV8|ipulito|33|9|0|0|0|
#GRLY8RP8P|Al-Bari|34|9|2|6|6|36:3:3:9,29:3:3:9
#GVYJ8R9VC|Sky|35|9|0|0|0|
#GV0P2YPLV|harsh clan|36|9|0|0|0|
#GJU0JLGPJ|ragnorok|37|8|2|5|5|37:3:3:8,34:2:2:8
#GUG9L9CGG|ragnorok2|38|8|2|6|6|33:3:3:9,35:3:3:9
#GUCYLJC0G|ak|39|8|2|1|1|27:1:1:8,6:0:0:12
#GCYJQ9LLC|coolfloper|40|9|0|0|0|
#QVCYYLQQJ|nate|41|8|0|0|0|
#QCQ0CQQ0R|little boy ben|42|8|0|0|0|
#R2YQJJ2VV|hog rider 23|43|7|2|6|6|43:3:3:6,38:3:3:8
#GVQVY9YP0|123iam a j w|44|7|2|4|4|40:2:2:8,39:2:2:8
#LV9QR0YJY|Doakes|45|7|0|0|0|
#GLP2U9U92|Hoseyah420|46|7|2|2|2|42:0:0:7,41:2:2:8
#GVGGY20C8|OTAAL|47|6|2|6|6|50:3:3:4,47:3:3:5
#GJ2U2VG28|dragon slayer23|48|6|2|6|6|48:3:3:6,46:3:3:6
#LVC2R8RPQ|SHAYAN FAROOQ|49|6|2|4|4|44:3:3:6,42:1:1:7
#GL0Y8UP28|dylAnhs|50|5|0|0|0|
""", False, False),

("8YUL00G92","1/9/26","سجاد حركة","30v30","""
#GQJUGLQRQ|stage6yo|1|14|1|3|3|1:3:3:13
#QPPLUJLJG|Francis|2|14|1|3|1|3:3:1:12
#QJQGQQ000|Buzz|3|13|1|3|3|13:3:3:14
#8J2V8998|DE1|4|11|1|3|3|4:3:3:12
#8L9J0R2QJ|SWAGMUFFIN90|5|11|1|3|3|5:3:3:11
#QV080U8UU|DARTH BARBARIAN|6|11|1|3|2|7:3:2:10
#QV9YYYPC2|BuzzBuzz|7|11|1|2|1|3:2:1:12
#L90UYRRJQ|SHAYAN|8|11|1|1|1|3:1:1:12
#R0RV2P0U0|Pharah|9|10|1|3|3|9:3:3:9
#GUC8829RR|BuzzBuzzBuzz|10|10|1|3|3|6:3:3:10
#GQQ0Q8QRR|spectazen|11|10|1|3|3|11:3:3:9
#LVJ8PQ2L8|Dashinaw|12|10|1|2|0|14:2:0:9
#GRJCLCC08|Anth0219|13|10|1|1|1|7:1:1:10
#GVYJULUQC|Vortex|14|9|1|3|3|14:3:3:9
#GVP9LUJYV|Lorenzone31|15|9|1|3|3|15:3:3:9
#R0RLQQYQG|Kite~|16|9|1|1|1|8:1:1:9
#R2GPPJ220|das|17|9|1|3|3|16:3:3:9
#R2YPVGPQL|BuzzerA|18|9|1|3|0|13:3:0:9
#GY8UPC9QL|BuzzerB|19|9|1|3|3|12:3:3:9
#QUQ0RUG29|rinz|20|9|1|3|3|20:3:3:8
#GQPPPGY9Y|KENNN|21|9|1|3|3|17:3:3:9
#GUYQCJCQL|icyace|22|9|1|3|3|22:3:3:8
#QJL9ULYY0|high|23|9|1|3|3|23:3:3:8
#GR9UUYR2Q|bread|24|9|1|3|3|18:3:3:9
#GL98VJQ8R|blackgamerxx5|25|9|1|3|3|25:3:3:8
#GJU0JLGPJ|ragnorok|26|8|1|3|3|19:3:3:9
#GUG9L9CGG|ragnorok2|27|8|1|3|3|24:3:3:9
#QVCYYLQQJ|nate|28|8|0|0|0|
#R2YQJJ2VV|hog rider 23|29|7|1|3|3|28:3:3:8
#LVC2R8RPQ|SHAYAN FAROOQ|30|6|0|0|0|
""", False, True),

("8YU9Q8QUQ","1/8/26","Stars Win","30v30","""
#GQJUGLQRQ|stage6yo|1|14|1|3|3|4:3:3:14
#QPPLUJLJG|Francis|2|14|1|2|2|5:2:2:13
#QJQGQQ000|Buzz|3|13|1|3|3|8:3:3:13
#8J2V8998|DE1|4|11|1|3|3|7:3:3:14
#8L9J0R2QJ|SWAGMUFFIN90|5|11|0|0|0|
#QV080U8UU|DARTH BARBARIAN|6|11|1|3|3|25:3:3:13
#QV9YYYPC2|BuzzBuzz|7|11|1|3|3|23:3:3:12
#L90UYRRJQ|SHAYAN|8|11|1|2|2|12:2:2:12
#R0RV2P0U0|Pharah|9|10|1|1|1|20:1:1:12
#GUC8829RR|BuzzBuzzBuzz|10|10|1|1|1|24:1:1:11
#GQQ0Q8QRR|spectazen|11|10|1|3|2|22:3:2:12
#LVJ8PQ2L8|Dashinaw|12|10|1|3|2|28:3:2:10
#GRJCLCC08|Anth0219|13|10|1|3|3|30:3:3:10
#GVYJULUQC|Vortex|14|9|1|1|1|14:1:1:12
#GVP9LUJYV|Lorenzone31|15|9|1|1|1|15:1:1:12
#R0RLQQYQG|Kite~|16|9|1|2|2|27:2:2:10
#R2GPPJ220|das|17|9|1|3|3|29:3:3:9
#R2YPVGPQL|BuzzerA|18|9|0|0|0|
#GY8UPC9QL|BuzzerB|19|9|0|0|0|
#QUQ0RUG29|rinz|20|9|1|3|3|21:3:3:12
#QJL9ULYY0|high|21|9|1|1|1|22:1:1:12
#GUYQCJCQL|icyace|22|9|1|2|2|26:2:2:10
#GQPPPGY9Y|KENNN|23|9|1|0|0|23:0:0:12
#GR9UUYR2Q|bread|24|9|1|0|0|22:0:0:12
#GL98VJQ8R|blackgamerxx5|25|9|1|1|1|28:1:1:10
#GJU0JLGPJ|ragnorok|26|8|0|0|0|
#GUG9L9CGG|ragnorok2|27|8|0|0|0|
#QVCYYLQQJ|nate|28|8|0|0|0|
#R2YQJJ2VV|hog rider 23|29|7|1|0|0|28:0:0:10
#LVC2R8RPQ|SHAYAN FAROOQ|30|6|0|0|0|
""", False, True),

("8YU20V90Q","1/7/26","Linne","30v30","""
#GQJUGLQRQ|stage6yo|1|14|1|3|0|2:3:0:11
#QPPLUJLJG|Francis|2|14|1|3|0|2:3:0:11
#QJQGQQ000|Buzz|3|13|1|3|0|6:3:0:10
#8J2V8998|DE1|4|11|1|3|3|26:3:3:10
#8L9J0R2QJ|SWAGMUFFIN90|5|11|1|3|0|27:3:0:11
#QV080U8UU|DARTH BARBARIAN|6|11|1|3|0|10:3:0:11
#QV9YYYPC2|BuzzBuzz|7|11|1|3|3|27:3:3:10
#L90UYRRJQ|SHAYAN|8|11|1|3|0|6:3:0:11
#R0RV2P0U0|Pharah|9|10|1|3|3|25:3:3:10
#GUC8829RR|BuzzBuzzBuzz|10|10|1|3|0|30:3:0:10
#GQQ0Q8QRR|spectazen|11|10|1|3|3|11:3:3:10
#LVJ8PQ2L8|Dashinaw|12|10|1|3|3|30:3:3:10
#GRJCLCC08|Anth0219|13|10|1|3|0|25:3:0:10
#GVYJULUQC|Vortex|14|9|1|3|3|6:3:3:10
#R0RLQQYQG|Kite~|15|9|1|3|0|2:3:0:10
#GVP9LUJYV|Lorenzone31|16|9|1|3|0|26:3:0:10
#R2YPVGPQL|BuzzerA|17|9|1|3|0|6:3:0:11
#GY8UPC9QL|BuzzerB|18|9|1|3|0|28:3:0:11
#R2GPPJ220|das|19|9|1|3|3|2:3:3:10
#QJL9ULYY0|high|20|9|1|3|3|28:3:3:11
#QUQ0RUG29|rinz|21|9|1|3|3|10:3:3:10
#GUYQCJCQL|icyace|22|9|1|3|0|28:3:0:10
#GQPPPGY9Y|KENNN|23|9|1|0|0|28:0:0:10
#GR9UUYR2Q|bread|24|9|1|2|0|6:2:0:11
#GL98VJQ8R|blackgamerxx5|25|9|1|3|0|10:3:0:10
#GJU0JLGPJ|ragnorok|26|8|1|3|0|26:3:0:10
#GUG9L9CGG|ragnorok2|27|8|1|3|0|30:3:0:10
#QVCYYLQQJ|nate|28|8|0|0|0|
#R2YQJJ2VV|hog rider 23|29|7|1|2|2|29:2:2:11
#LVC2R8RPQ|SHAYAN FAROOQ|30|6|0|0|0|
""", False, True),

("8YCUGRVLC","1/6/26","VOLDERM","30v30","""
#GQJUGLQRQ|stage6yo|1|14|1|1|1|1:1:1:15
#QPPLUJLJG|Francis|2|14|1|1|0|1:1:0:15
#QJQGQQ000|Buzz|3|13|1|3|3|3:3:3:13
#8J2V8998|DE1|4|11|1|3|3|7:3:3:11
#8L9J0R2QJ|SWAGMUFFIN90|5|11|1|3|3|8:3:3:10
#QV080U8UU|DARTH BARBARIAN|6|11|1|2|2|5:2:2:12
#QV9YYYPC2|BuzzBuzz|7|11|1|3|3|4:3:3:12
#L90UYRRJQ|SHAYAN|8|11|1|3|3|6:3:3:11
#R0RV2P0U0|Pharah|9|10|1|3|3|9:3:3:10
#GUC8829RR|BuzzBuzzBuzz|10|10|1|2|2|10:2:2:10
#GQQ0Q8QRR|spectazen|11|10|1|3|3|12:3:3:10
#LVJ8PQ2L8|Dashinaw|12|10|1|3|0|29:3:0:8
#GRJCLCC08|Anth0219|13|10|1|1|1|22:1:1:9
#GVYJULUQC|Vortex|14|9|1|3|3|14:3:3:10
#GVP9LUJYV|Lorenzone31|15|9|1|2|2|15:2:2:10
#R0RLQQYQG|Kite~|16|9|1|3|3|16:3:3:10
#R2YPVGPQL|BuzzerA|17|9|1|3|3|18:3:3:10
#GY8UPC9QL|BuzzerB|18|9|1|3|3|20:3:3:9
#R2GPPJ220|das|19|9|1|3|3|19:3:3:11
#QJL9ULYY0|high|20|9|1|2|2|26:2:2:9
#QUQ0RUG29|rinz|21|9|1|3|3|17:3:3:11
#GUYQCJCQL|icyace|22|9|1|3|3|23:3:3:9
#GQPPPGY9Y|KENNN|23|9|1|3|3|27:3:3:9
#GL98VJQ8R|blackgamerxx5|24|9|1|3|3|29:3:3:8
#GR9UUYR2Q|bread|25|9|1|0|0|27:0:0:9
#GJU0JLGPJ|ragnorok|26|8|0|0|0|
#GUG9L9CGG|ragnorok2|27|8|1|3|2|30:3:2:8
#QVCYYLQQJ|nate|28|8|0|0|0|
#R2YQJJ2VV|hog rider 23|29|7|1|1|1|30:1:1:8
#LVC2R8RPQ|SHAYAN FAROOQ|30|6|0|0|0|
""", False, True),

("8YCJ8YG9R","1/5/26","فرزند کوروش","30v30","""
#GQJUGLQRQ|stage6yo|1|14|1|3|3|1:3:3:11
#QPPLUJLJG|Francis|2|14|1|3|3|20:3:3:8
#QJQGQQ000|Buzz|3|13|1|3|3|11:3:3:7
#8J2V8998|DE1|4|11|1|3|3|2:3:3:10
#8L9J0R2QJ|SWAGMUFFIN90|5|11|1|3|3|23:3:3:7
#QV080U8UU|DARTH BARBARIAN|6|11|1|3|3|21:3:3:7
#QV9YYYPC2|BuzzBuzz|7|11|1|3|3|10:3:3:7
#L90UYRRJQ|SHAYAN|8|11|1|3|3|16:3:3:7
#R0RV2P0U0|Pharah|9|10|1|3|3|9:3:3:7
#GUC8829RR|BuzzBuzzBuzz|10|10|1|3|3|12:3:3:7
#GQQ0Q8QRR|spectazen|11|10|1|3|3|17:3:3:7
#LVJ8PQ2L8|Dashinaw|12|10|1|3|3|8:3:3:8
#GRJCLCC08|Anth0219|13|10|1|3|3|19:3:3:7
#GVYJULUQC|Vortex|14|9|1|3|3|14:3:3:7
#GVP9LUJYV|Lorenzone31|15|9|1|3|3|7:3:3:7
#R0RLQQYQG|Kite~|16|9|1|3|3|6:3:3:8
#R2YPVGPQL|BuzzerA|17|9|1|3|3|13:3:3:7
#GY8UPC9QL|BuzzerB|18|9|1|3|3|15:3:3:7
#R2GPPJ220|das|19|9|1|3|3|3:3:3:9
#QUQ0RUG29|rinz|20|9|1|3|3|4:3:3:8
#GUYQCJCQL|icyace|21|9|1|3|3|24:3:3:7
#GQPPPGY9Y|KENNN|22|9|1|3|3|22:3:3:7
#GR9UUYR2Q|bread|23|9|1|1|0|3:1:0:9
#GL98VJQ8R|blackgamerxx5|24|9|1|3|0|20:3:0:8
#QJL9ULYY0|high|25|9|1|3|3|25:3:3:7
#GJU0JLGPJ|ragnorok|26|8|1|3|3|18:3:3:8
#GUG9L9CGG|ragnorok2|27|8|1|3|3|30:3:3:8
#QVCYYLQQJ|nate|28|8|0|0|0|
#R2YQJJ2VV|hog rider 23|29|7|1|3|3|29:3:3:7
#LVC2R8RPQ|SHAYAN FAROOQ|30|6|1|3|3|27:3:3:8
""", False, True),

("8YCQR0QVR","1/4/26","salchipapa","30v30","""
#GQJUGLQRQ|stage6yo|1|14|1|3|3|1:3:3:13
#QPPLUJLJG|Francis|2|14|1|3|3|2:3:3:12
#QJQGQQ000|Buzz|3|13|1|3|3|6:3:3:10
#8J2V8998|DE1|4|11|1|3|3|4:3:3:11
#8L9J0R2QJ|SWAGMUFFIN90|5|11|1|3|3|5:3:3:10
#QV080U8UU|DARTH BARBARIAN|6|11|1|3|2|8:3:2:10
#QV9YYYPC2|BuzzBuzz|7|11|1|3|3|7:3:3:10
#L90UYRRJQ|SHAYAN|8|11|1|3|3|3:3:3:11
#R0RV2P0U0|Pharah|9|10|1|3|3|9:3:3:10
#GUC8829RR|BuzzBuzzBuzz|10|10|1|3|3|12:3:3:9
#GQQ0Q8QRR|spectazen|11|10|1|3|3|25:3:3:8
#LVJ8PQ2L8|Dashinaw|12|10|1|3|3|18:3:3:9
#GRJCLCC08|Anth0219|13|10|1|1|1|8:1:1:10
#GVYJULUQC|Vortex|14|9|1|3|3|14:3:3:10
#R0RLQQYQG|Kite~|15|9|1|3|3|11:3:3:9
#GVP9LUJYV|Lorenzone31|16|9|1|3|3|15:3:3:9
#R2YPVGPQL|BuzzerA|17|9|1|3|3|13:3:3:9
#GY8UPC9QL|BuzzerB|18|9|1|3|3|16:3:3:9
#R2GPPJ220|das|19|9|1|3|3|19:3:3:9
#QUQ0RUG29|rinz|20|9|1|3|3|10:3:3:10
#GUYQCJCQL|icyace|21|9|1|3|3|21:3:3:9
#GQPPPGY9Y|KENNN|22|9|1|3|3|22:3:3:8
#GR9UUYR2Q|bread|23|9|1|2|2|20:2:2:9
#QJL9ULYY0|high|24|9|1|3|3|24:3:3:9
#GL98VJQ8R|blackgamerxx5|25|9|1|3|3|17:3:3:9
#GJU0JLGPJ|ragnorok|26|8|1|3|3|28:3:3:6
#GUG9L9CGG|ragnorok2|27|8|1|3|3|23:3:3:9
#QVCYYLQQJ|nate|28|8|0|0|0|
#R2YQJJ2VV|hog rider 23|29|7|1|3|3|29:3:3:5
#LVC2R8RPQ|SHAYAN FAROOQ|30|6|1|1|1|27:1:1:7
""", False, True),

("8YCYRJ88Q","1/3/26","ME YOU BADRi313","30v30","""
#QPPLUJLJG|Francis|1|14|1|3|3|8:3:3:9
#GQJUGLQRQ|stage6yo|2|14|1|3|3|1:3:3:11
#QJQGQQ000|Buzz|3|13|1|3|3|5:3:3:10
#8J2V8998|DE1|4|11|1|3|3|3:3:3:10
#QV080U8UU|DARTH BARBARIAN|5|11|0|0|0|
#8L9J0R2QJ|SWAGMUFFIN90|6|11|1|3|3|4:3:3:10
#QV9YYYPC2|BuzzBuzz|7|11|1|3|3|6:3:3:10
#L90UYRRJQ|SHAYAN|8|11|1|3|1|2:3:1:11
#R0RV2P0U0|Pharah|9|10|1|3|3|9:3:3:10
#GUC8829RR|BuzzBuzzBuzz|10|10|1|3|3|7:3:3:9
#GQQ0Q8QRR|spectazen|11|10|1|3|3|10:3:3:9
#GRJCLCC08|Anth0219|12|10|1|3|3|16:3:3:9
#LVJ8PQ2L8|Dashinaw|13|10|1|3|3|17:3:3:9
#R0RLQQYQG|Kite~|14|9|0|0|0|
#GVYJULUQC|Vortex|15|9|1|3|3|18:3:3:9
#GVP9LUJYV|Lorenzone31|16|9|1|3|3|15:3:3:9
#R2YPVGPQL|BuzzerA|17|9|1|3|3|13:3:3:9
#GY8UPC9QL|BuzzerB|18|9|1|3|3|14:3:3:9
#R2GPPJ220|das|19|9|1|3|3|19:3:3:9
#QUQ0RUG29|rinz|20|9|1|3|3|11:3:3:9
#GUYQCJCQL|icyace|21|9|1|3|3|20:3:3:9
#GQPPPGY9Y|KENNN|22|9|1|3|3|30:3:3:9
#GR9UUYR2Q|bread|23|9|1|2|2|2:2:2:11
#QJL9ULYY0|high|24|8|1|2|2|26:2:2:9
#GL98VJQ8R|blackgamerxx5|25|8|1|3|3|27:3:3:9
#GJU0JLGPJ|ragnorok|26|8|1|2|2|29:2:2:9
#GUG9L9CGG|ragnorok2|27|8|1|3|3|28:3:3:9
#QVCYYLQQJ|nate|28|8|0|0|0|
#R2YQJJ2VV|hog rider 23|29|6|1|0|0|30:0:0:9
#LVC2R8RPQ|SHAYAN FAROOQ|30|6|0|0|0|
""", False, True),

("259198024","1/1/26","DRAGON 9070","40v40","""
#QPPLUJLJG|Francis|1|14|2|5|5|1:2:2:15,2:3:3:13
#GQJUGLQRQ|stage6yo|2|13|2|6|6|3:3:3:13,4:3:3:11
#QJQGQQ000|Buzz|3|13|2|6|6|32:3:3:8,33:3:3:8
#8L9J0R2QJ|SWAGMUFFIN90|4|11|2|4|0|3:2:0:13,4:2:0:11
#8J2V8998|DE1|5|11|2|3|3|7:3:3:10,1:0:0:15
#QV9YYYPC2|BuzzBuzz|6|11|2|6|4|15:3:1:9,21:3:3:10
#L90UYRRJQ|SHAYAN|7|11|2|6|6|5:3:3:11,31:3:3:11
#GUULVJCQ8|dylan|8|11|2|4|0|11:3:0:10,21:1:0:10
#R0RV2P0U0|Pharah|9|10|2|6|6|9:3:3:10,8:3:3:10
#GQQ0Q8QRR|spectazen|10|10|2|6|6|10:3:3:10,34:3:3:8
#GRJCLCC08|Anth0219|11|10|2|6|6|17:3:3:9,19:3:3:10
#GUC8829RR|BuzzBuzzBuzz|12|10|2|6|6|22:3:3:10,27:3:3:8
#R0RLQQYQG|Kite~|13|9|1|0|0|21:0:0:10
#LVJ8PQ2L8|Dashinaw|14|9|2|5|5|15:2:2:9,20:3:3:9
#GVP9LUJYV|Lorenzone31|15|9|2|6|6|13:3:3:9,11:3:3:10
#GVYJULUQC|Vortex|16|9|2|6|5|12:3:3:9,14:3:2:9
#R2YPVGPQL|BuzzerA|17|9|2|6|5|28:3:2:8,29:3:3:9
#GY8UPC9QL|BuzzerB|18|9|2|6|3|30:3:3:8,31:3:0:9
#GJCVLG9R8|Grouter|19|9|0|0|0|
#R2GPPJ220|das|20|9|2|6|6|16:3:3:9,18:3:3:9
#GUYQCJCQL|icyace|21|9|2|6|2|37:3:2:7,11:3:0:10
#QUQ0RUG29|rinz|22|9|2|4|4|23:3:3:8,14:1:1:9
#GQPPPGY9Y|KENNN|23|9|2|3|3|24:3:3:9,20:0:0:9
#GR9UUYR2Q|bread|24|9|0|0|0|
#QJL9ULYY0|high|25|8|2|6|6|35:3:3:8,36:3:3:7
#GL98VJQ8R|blackgamerxx5|26|8|2|6|6|26:3:3:8,25:3:3:8
#GVYJ8R9VC|Sky|27|9|0|0|0|
#GV0P2YPLV|harsh clan|28|8|0|0|0|
#GUCYLJC0G|ak|29|8|2|1|1|28:1:1:8,27:0:0:8
#GJU0JLGPJ|ragnorok|30|8|2|4|4|38:3:3:7,37:1:1:7
#QVCYYLQQJ|nate|31|8|0|0|0|
#GUG9L9CGG|ragnorok2|32|8|1|0|0|35:0:0:8
#R2JPC2JVP|Hubi|33|8|0|0|0|
#QCQ0CQQ0R|little boy ben|34|8|1|0|0|1:0:0:15
#GCYJQ9LLC|coolfloper|35|8|0|0|0|
#LV9QR0YJY|Doakes|36|7|0|0|0|
#GUJVGVYCG|Brody 226|37|8|0|0|0|
#R2YQJJ2VV|hog rider 23|38|6|2|6|6|39:3:3:6,40:3:3:5
#LVC2R8RPQ|SHAYAN FAROOQ|39|6|0|0|0|
#GL0Y8UP28|dylAnhs|40|5|0|0|0|
""", False, False),

("258921956","12/29/25","TRIDEN","35v35","""
#GQJUGLQRQ|stage6yo|1|13|2|6|6|12:3:3:10,14:3:3:10
#QJQGQQ000|Buzz|2|13|2|4|4|1:2:2:13,2:2:2:14
#8J2V8998|DE1|3|11|2|6|4|6:3:1:10,8:3:3:10
#8L9J0R2QJ|SWAGMUFFIN90|4|11|2|3|1|22:3:1:9,1:0:0:13
#QV9YYYPC2|BuzzBuzz|5|11|2|6|5|4:3:3:12,3:3:2:12
#L90UYRRJQ|SHAYAN|6|11|2|4|4|5:3:3:11,3:1:1:12
#GUULVJCQ8|dylan|7|11|0|0|0|
#R0RV2P0U0|Pharah|8|10|2|5|5|6:2:2:10,7:3:3:10
#GQQ0Q8QRR|spectazen|9|10|2|6|3|27:3:2:9,11:3:1:10
#GUC8829RR|BuzzBuzzBuzz|10|9|2|6|6|16:3:3:10,15:3:3:9
#R0RLQQYQG|Kite~|11|9|2|6|2|26:3:1:9,29:3:1:9
#LVJ8PQ2L8|Dashinaw|12|9|2|5|5|29:2:2:9,32:3:3:8
#GVP9LUJYV|Lorenzone31|13|9|2|6|6|13:3:3:10,9:3:3:10
#R2YPVGPQL|BuzzerA|14|9|2|5|5|21:3:3:9,22:2:2:9
#GY8UPC9QL|BuzzerB|15|9|2|6|6|17:3:3:9,19:3:3:9
#GVYJULUQC|Vortex|16|9|2|4|4|11:2:2:10,23:2:2:9
#GJCVLG9R8|Grouter|17|9|0|0|0|
#R2GPPJ220|das|18|9|2|6|6|18:3:3:9,20:3:3:9
#GRJCLCC08|Anth0219|19|10|2|5|5|26:2:2:9,24:3:3:9
#QUQ0RUG29|rinz|20|9|2|5|5|25:2:2:9,10:3:3:10
#QJL9ULYY0|high|21|8|2|6|6|34:3:3:8,33:3:3:8
#GV9QCGVQ8|Broke Oak|22|9|0|0|0|
#GQPPPGY9Y|KENNN|23|9|2|5|4|28:3:3:9,31:2:1:8
#GL98VJQ8R|blackgamerxx5|24|8|2|4|4|30:3:3:9,27:1:1:9
#GR9UUYR2Q|bread|25|9|0|0|0|
#GV0P2YPLV|harsh clan|26|8|0|0|0|
#GVYJ8R9VC|Sky|27|9|2|2|0|31:1:0:8,27:1:0:9
#GUYQCJCQL|icyace|28|9|2|6|2|25:3:1:9,23:3:1:9
#GUCYLJC0G|ak|29|8|0|0|0|
#QVCYYLQQJ|nate|30|8|0|0|0|
#GUG9L9CGG|ragnorok2|31|8|2|4|4|31:1:1:8,35:3:3:8
#R2JPC2JVP|Hubi|32|8|0|0|0|
#QCQ0CQQ0R|little boy ben|33|8|0|0|0|
#GCYJQ9LLC|coolfloper|34|8|0|0|0|
#LV9QR0YJY|Doakes|35|7|0|0|0|
""", False, False),

("258419057","12/26/25","紫禁之巅","35v35","""
#GQJUGLQRQ|stage6yo|1|13|2|6|6|2:3:3:14,1:3:3:17
#QJQGQQ000|Buzz|2|13|2|6|2|10:3:1:10,16:3:1:9
#8L9J0R2QJ|SWAGMUFFIN90|3|11|2|4|2|30:3:2:8,2:1:0:14
#8J2V8998|DE1|4|11|2|6|6|4:3:3:12,8:3:3:10
#QV9YYYPC2|BuzzBuzz|5|11|2|6|4|3:3:1:11,9:3:3:10
#L90UYRRJQ|SHAYAN|6|11|2|5|5|3:2:2:11,5:3:3:11
#R0RV2P0U0|Pharah|7|10|2|6|6|7:3:3:10,6:3:3:11
#GQQ0Q8QRR|spectazen|8|10|2|6|6|28:3:3:8,29:3:3:8
#GUULVJCQ8|dylan|9|10|2|2|1|30:1:1:8,35:1:0:8
#GUC8829RR|BuzzBuzzBuzz|10|9|2|6|6|20:3:3:9,21:3:3:9
#R0RLQQYQG|Kite~|11|9|2|5|5|11:3:3:10,10:2:2:10
#LVJ8PQ2L8|Dashinaw|12|9|2|5|5|16:2:2:9,17:3:3:9
#R2YPVGPQL|BuzzerA|13|9|2|6|3|23:3:1:8,25:3:2:9
#GY8UPC9QL|BuzzerB|14|9|2|6|4|26:3:1:8,27:3:3:9
#GVP9LUJYV|Lorenzone31|15|9|2|6|6|15:3:3:9,13:3:3:9
#GVYJULUQC|Vortex|16|9|2|6|4|14:3:3:9,18:3:1:9
#GRJCLCC08|Anth0219|17|10|0|0|0|
#QUQ0RUG29|rinz|18|9|2|5|5|18:2:2:9,12:3:3:10
#GV9QCGVQ8|Broke Oak|19|9|0|0|0|
#R2GPPJ220|das|20|8|2|6|5|19:3:3:9,22:3:2:9
#QJL9ULYY0|high|21|8|2|3|3|22:1:1:9,26:2:2:8
#GV0P2YPLV|harsh clan|22|8|0|0|0|
#GVYJ8R9VC|Sky|23|9|2|4|4|31:3:3:9,32:1:1:9
#GR9UUYR2Q|bread|24|8|2|5|4|33:2:2:8,35:3:2:8
#GQPPPGY9Y|KENNN|25|8|2|6|6|24:3:3:9,34:3:3:8
#GL98VJQ8R|blackgamerxx5|26|8|2|3|3|23:2:2:8,25:1:1:9
#GUYQCJCQL|icyace|27|8|2|6|3|32:3:2:9,33:3:1:8
#GUCYLJC0G|ak|28|8|0|0|0|
#QVCYYLQQJ|nate|29|8|2|3|0|35:3:0:8,29:0:0:8
#R2JPC2JVP|Hubi|30|8|0|0|0|
#GUG9L9CGG|ragnorok2|31|8|0|0|0|
#QCQ0CQQ0R|little boy ben|32|8|2|1|1|35:1:1:8,33:0:0:8
#LV9QR0YJY|Doakes|33|7|0|0|0|
#GCYJQ9LLC|coolfloper|34|7|0|0|0|
#GUJVGVYCG|Brody 226|35|8|0|0|0|
""", False, False),

("258140750","12/24/25","DHARM HINDU","20v20","""
#GQJUGLQRQ|stage6yo|1|13|2|5|5|2:3:3:12,1:2:2:15
#QJQGQQ000|Buzz|2|13|2|6|5|3:3:3:12,4:3:2:11
#8L9J0R2QJ|SWAGMUFFIN90|3|11|2|1|0|5:1:0:12,4:0:0:11
#8J2V8998|DE1|4|11|2|5|5|7:3:3:10,6:2:2:11
#QV9YYYPC2|BuzzBuzz|5|11|2|6|3|6:3:1:11,8:3:2:11
#L90UYRRJQ|SHAYAN|6|11|2|4|4|4:1:1:11,5:3:3:12
#R0RV2P0U0|Pharah|7|10|2|6|2|15:3:1:9,16:3:1:9
#GQQ0Q8QRR|spectazen|8|10|0|0|0|
#GUC8829RR|BuzzBuzzBuzz|9|9|2|6|6|9:3:3:9,10:3:3:9
#R0RLQQYQG|Kite~|10|9|2|6|6|11:3:3:9,12:3:3:9
#LVJ8PQ2L8|Dashinaw|11|9|2|4|4|16:2:2:9,15:2:2:9
#R2YPVGPQL|BuzzerA|12|9|1|3|1|18:3:1:8
#GY8UPC9QL|BuzzerB|13|9|1|3|2|19:3:2:8
#GJCVLG9R8|Grouter|14|9|0|0|0|
#GVYJULUQC|Vortex|15|9|2|3|0|1:0:0:15,15:3:0:9
#R2GPPJ220|das|16|8|2|6|6|14:3:3:9,17:3:3:9
#GR9UUYR2Q|bread|17|8|2|4|4|19:1:1:8,20:3:3:9
#GL98VJQ8R|blackgamerxx5|18|8|2|5|5|18:2:2:8,13:3:3:9
#GQPPPGY9Y|KENNN|19|8|2|4|1|20:3:0:9,8:1:1:11
#GUYQCJCQL|icyace|20|8|1|1|0|8:1:0:11
""", False, False),

("257749150","12/20/25","شکست ناپذیر 2","30v30","""
#GQJUGLQRQ|stage6yo|1|13|2|2|2|2:2:2:14,1:0:0:17
#QJQGQQ000|Buzz|2|13|2|4|2|1:1:1:17,3:3:1:10
#8J2V8998|DE1|3|11|2|3|3|6:3:3:10,1:0:0:17
#8L9J0R2QJ|SWAGMUFFIN90|4|11|2|6|2|17:3:1:9,18:3:1:9
#QV9YYYPC2|BuzzBuzz|5|11|2|6|4|16:3:1:11,5:3:3:11
#L90UYRRJQ|SHAYAN|6|11|2|4|4|3:2:2:10,16:2:2:11
#R0RV2P0U0|Pharah|7|10|2|6|6|7:3:3:10,8:3:3:9
#R2LJCYYQP|Zak|8|9|0|0|0|
#GUC8829RR|BuzzBuzzBuzz|9|9|2|6|5|11:3:3:9,12:3:2:9
#R0RLQQYQG|Kite~|10|9|2|6|6|9:3:3:9,10:3:3:9
#GQQ0Q8QRR|spectazen|11|9|2|3|2|26:3:2:8,2:0:0:14
#R2YPVGPQL|BuzzerA|12|9|2|6|5|13:3:2:9,15:3:3:9
#GY8UPC9QL|BuzzerB|13|9|2|5|2|16:3:0:9,17:2:2:9
#LVJ8PQ2L8|Dashinaw|14|9|2|4|4|13:1:1:9,14:3:3:9
#GUULVJCQ8|dylan|15|10|2|3|0|13:0:0:9,14:3:0:9
#GV9LYVQCG|TyrantLeo|16|9|0|0|0|
#GGLUGC9R0|idk|17|9|0|0|0|
#GVYJULUQC|Vortex|18|9|2|6|6|20:3:3:9,23:3:3:8
#GRJCLCC08|Anth0219|19|10|1|1|1|12:1:1:9
#QUQ0RUG29|rinz|20|9|2|6|0|24:3:0:8,22:3:0:8
#GVP9LUJYV|Lorenzone31|21|9|2|5|5|18:2:2:9,19:3:3:9
#QJL9ULYY0|high|22|8|2|6|6|27:3:3:8,28:3:3:8
#R2GPPJ220|das|23|8|2|6|6|21:3:3:8,22:3:3:8
#GR9UUYR2Q|bread|24|8|2|2|2|25:1:1:8,26:1:1:8
#GQPPPGY9Y|KENNN|25|8|2|6|6|29:3:3:6,30:3:3:5
#GUYQCJCQL|icyace|26|8|2|6|3|25:3:2:8,24:3:1:8
#QVCYYLQQJ|nate|27|8|1|2|2|24:2:2:8
#R2JPC2JVP|Hubi|28|8|0|0|0|
#LV9QR0YJY|Doakes|29|7|0|0|0|
#GL0Y8UP28|dylAnhs|30|5|1|0|0|30:0:0:5
""", False, False),

("257369163","12/18/25","Nine Eleven","30v30","""
#GQJUGLQRQ|stage6yo|1|13|2|6|3|1:3:3:14,30:3:0:5
#QJQGQQ000|Buzz|2|13|2|6|6|2:3:3:13,3:3:3:13
#QV9YYYPC2|BuzzBuzz|3|11|2|6|5|4:3:2:11,5:3:3:11
#8J2V8998|DE1|4|11|2|6|5|7:3:3:10,6:3:2:11
#8L9J0R2QJ|SWAGMUFFIN90|5|11|2|4|0|6:1:0:11,7:3:0:10
#L90UYRRJQ|SHAYAN|6|11|2|2|2|4:1:1:11,6:1:1:11
#R0RV2P0U0|Pharah|7|10|2|6|4|27:3:3:7,9:3:1:9
#GUC8829RR|BuzzBuzzBuzz|8|9|2|6|6|8:3:3:9,10:3:3:9
#R0RLQQYQG|Kite~|9|9|1|0|0|1:0:0:14
#GQQ0Q8QRR|spectazen|10|9|2|6|6|24:3:3:8,25:3:3:9
#GY8UPC9QL|BuzzerB|11|9|2|6|6|16:3:3:8,17:3:3:8
#R2YPVGPQL|BuzzerA|12|9|2|6|5|14:3:3:8,15:3:2:8
#LVJ8PQ2L8|Dashinaw|13|9|2|5|5|9:2:2:9,11:3:3:8
#GQRLCJPPP|jimmyNoCricket|14|9|0|0|0|
#GV9LYVQCG|TyrantLeo|15|9|0|0|0|
#GRJCLCC08|Anth0219|16|10|2|3|3|26:3:3:8,1:0:0:14
#QUQ0RUG29|rinz|17|9|2|6|3|12:3:3:9,19:3:0:9
#GVYJULUQC|Vortex|18|9|2|6|6|20:3:3:8,23:3:3:8
#GVP9LUJYV|Lorenzone31|19|8|2|6|0|21:3:0:8,19:3:0:9
#GUULVJCQ8|dylan|20|9|0|0|0|
#R2GPPJ220|das|21|8|2|6|6|19:3:3:9,18:3:3:8
#QJL9ULYY0|high|22|8|2|6|5|22:3:2:8,21:3:3:8
#GL98VJQ8R|blackgamerxx5|23|8|2|2|2|15:1:1:8,22:1:1:8
#GVYJ8R9VC|Sky|24|8|2|4|4|30:3:3:5,28:1:1:7
#GUYQCJCQL|icyace|25|8|2|6|0|13:3:0:10,12:3:0:9
#QVCYYLQQJ|nate|26|8|2|4|2|28:3:2:7,13:1:0:10
#GR9UUYR2Q|bread|27|8|2|3|0|1:0:0:14,19:3:0:9
#GQPPPGY9Y|KENNN|28|8|2|6|6|13:3:3:10,29:3:3:6
#R2JPC2JVP|Hubi|29|8|0|0|0|
#GL0Y8UP28|dylAnhs|30|5|0|0|0|
""", False, False),

("256975844","12/15/25","TECHNO","40v40","""
#GQJUGLQRQ|stage6yo|1|13|2|5|5|1:2:2:14,4:3:3:10
#QJQGQQ000|Buzz|2|13|2|5|5|3:2:2:13,2:3:3:13
#QV9YYYPC2|BuzzBuzz|3|11|2|6|2|8:3:1:9,14:3:1:9
#L90UYRRJQ|SHAYAN|4|11|2|6|6|12:3:3:9,15:3:3:9
#8J2V8998|DE1|5|11|2|6|3|24:3:1:8,25:3:2:8
#R0RV2P0U0|Pharah|6|10|2|6|6|6:3:3:9,5:3:3:10
#GUC8829RR|BuzzBuzzBuzz|7|9|2|6|5|30:3:3:8,31:3:2:8
#R0RLQQYQG|Kite~|8|9|2|6|6|7:3:3:9,9:3:3:9
#GQQ0Q8QRR|spectazen|9|9|2|6|6|28:3:3:8,29:3:3:8
#GJCVLG9R8|Grouter|10|9|0|0|0|
#LVJ8PQ2L8|Dashinaw|11|9|2|6|6|10:3:3:9,11:3:3:9
#GQRLCJPPP|jimmyNoCricket|12|9|2|0|0|3:0:0:13,1:0:0:14
#GV9LYVQCG|TyrantLeo|13|9|2|6|6|27:3:3:8,32:3:3:9
#GRJCLCC08|Anth0219|14|10|2|5|5|8:2:2:9,13:3:3:9
#QUQ0RUG29|rinz|15|9|2|5|4|19:3:2:8,14:2:2:9
#GUURLG2LP|sjbxhxhdbdjshz|16|9|0|0|0|
#G998VUVCY|Ragnor|17|9|0|0|0|
#R2YPVGPQL|BuzzerA|18|9|2|6|6|35:3:3:8,38:3:3:7
#GY8UPC9QL|BuzzerB|19|9|2|6|6|39:3:3:8,40:3:3:6
#GV9QCGVQ8|Broke Oak|20|8|0|0|0|
#GVP9LUJYV|Lorenzone31|21|8|2|3|2|24:2:2:8,21:1:0:8
#GVYJULUQC|Vortex|22|8|2|6|6|18:3:3:8,17:3:3:8
#GV0P2YPLV|harsh clan|23|8|0|0|0|
#GUCYLJC0G|ak|24|8|0|0|0|
#R2GPPJ220|das|25|8|2|6|6|26:3:3:8,23:3:3:8
#GUULVJCQ8|dylan|26|9|2|3|3|15:0:0:9,16:3:3:9
#GVYJ8R9VC|Sky|27|8|2|1|0|34:1:0:8,38:0:0:7
#GUYQCJCQL|icyace|28|8|2|6|3|21:3:2:8,20:3:1:8
#R2JPC2JVP|Hubi|29|8|0|0|0|
#GR9UUYR2Q|bread|30|8|2|4|4|21:1:1:8,37:3:3:8
#QVCYYLQQJ|nate|31|8|2|2|2|19:1:1:8,25:1:1:8
#GQPPPGY9Y|KENNN|32|8|2|5|5|20:2:2:8,36:3:3:8
#GUG9L9CGG|ragnorok2|33|8|0|0|0|
#QJL9ULYY0|high|34|8|2|6|6|34:3:3:8,22:3:3:9
#GL98VJQ8R|blackgamerxx5|35|8|2|4|4|31:1:1:8,33:3:3:8
#GQ82JLQ8J|far_az132|36|8|0|0|0|
#GCYJQ9LLC|coolfloper|37|7|0|0|0|
#QCQ0CQQ0R|little boy ben|38|7|0|0|0|
#LV9QR0YJY|Doakes|39|7|0|0|0|
#GURQ8UYYU|sirawesomeman|40|7|0|0|0|
""", False, False),

("256573235","12/13/25","♡﷽♡","40v40","""
#GQJUGLQRQ|stage6yo|1|13|2|6|6|3:3:3:12,25:3:3:8
#QJQGQQ000|Buzz|2|13|2|5|5|1:2:2:16,2:3:3:15
#QV9YYYPC2|BuzzBuzz|3|11|2|6|6|9:3:3:9,7:3:3:9
#8L9J0R2QJ|SWAGMUFFIN90|4|11|2|6|4|28:3:2:8,29:3:2:8
#8J2V8998|DE1|5|10|2|6|6|5:3:3:9,40:3:3:6
#R0RV2P0U0|Pharah|6|10|2|6|5|4:3:3:10,6:3:2:9
#R2LJCYYQP|Zak|7|9|0|0|0|
#GUC8829RR|BuzzBuzzBuzz|8|9|2|6|6|8:3:3:9,10:3:3:9
#R0RLQQYQG|Kite~|9|9|2|6|4|32:3:2:8,37:3:2:8
#GJCVLG9R8|Grouter|10|9|2|6|6|12:3:3:9,13:3:3:9
#GQQ0Q8QRR|spectazen|11|9|2|6|6|11:3:3:9,19:3:3:8
#LVJ8PQ2L8|Dashinaw|12|9|2|3|3|39:3:3:5,32:0:0:8
#GQRLCJPPP|jimmyNoCricket|13|9|1|1|1|6:1:1:9
#GRJCLCC08|Anth0219|14|10|2|3|3|30:3:3:8,1:0:0:16
#QUQ0RUG29|rinz|15|9|1|3|3|23:3:3:8
#GV9LYVQCG|TyrantLeo|16|9|1|0|0|15:0:0:8
#R2YPVGPQL|BuzzerA|17|8|2|6|5|16:3:3:9,18:3:2:8
#GY8UPC9QL|BuzzerB|18|9|2|6|6|20:3:3:9,22:3:3:8
#GV9QCGVQ8|Broke Oak|19|8|2|4|4|35:3:3:9,37:1:1:8
#GVP9LUJYV|Lorenzone31|20|8|2|6|6|27:3:3:8,38:3:3:8
#GV0P2YPLV|harsh clan|21|8|0|0|0|
#GVYJULUQC|Vortex|22|8|2|4|4|18:1:1:8,17:3:3:8
#GUCYLJC0G|ak|23|8|0|0|0|
#R2GPPJ220|das|24|8|2|6|6|24:3:3:9,21:3:3:9
#GVYJ8R9VC|Sky|25|8|1|3|1|26:3:1:8
#GUYQCJCQL|icyace|26|8|2|6|6|15:3:3:8,14:3:3:8
#GUULVJCQ8|dylan|27|9|2|2|2|29:1:1:8,28:1:1:8
#R2JPC2JVP|Hubi|28|8|0|0|0|
#GR9UUYR2Q|bread|29|8|2|3|2|32:1:0:8,26:2:2:8
#QVCYYLQQJ|nate|30|8|2|3|0|22:0:0:8,31:3:0:9
#GQPPPGY9Y|KENNN|31|8|2|5|3|33:3:3:8,36:2:0:8
#QJL9ULYY0|high|32|8|2|4|4|34:3:3:8,32:1:1:8
#GUG9L9CGG|ragnorok2|33|8|0|0|0|
#GL98VJQ8R|blackgamerxx5|34|7|2|6|6|36:3:3:8,31:3:3:9
#GQ82JLQ8J|far_az132|35|8|0|0|0|
#GCYJQ9LLC|coolfloper|36|7|0|0|0|
#LV9QR0YJY|Doakes|37|7|0|0|0|
#QCQ0CQQ0R|little boy ben|38|7|0|0|0|
#GUJVGVYCG|Brody 226|39|8|0|0|0|
#GL0Y8UP28|dylAnhs|40|5|0|0|0|
""", False, False),

("8QCCR22LC","12/10/25","Winners","30v30","""
#GQJUGLQRQ|stage6yo|1|13|1|1|1|7:1:1:14
#QJQGQQ000|Buzz|2|13|1|3|3|2:3:3:13
#QV9YYYPC2|BuzzBuzz|3|11|1|2|2|6:2:2:11
#R2LJCYYQP|Zak|4|9|0|0|0|
#GUC8829RR|BuzzBuzzBuzz|5|9|1|2|2|26:2:2:10
#R0RLQQYQG|Kite~|6|9|1|0|0|6:0:0:11
#GJCVLG9R8|Grouter|7|9|0|0|0|
#GGLUGC9R0|idk|8|9|0|0|0|
#LVJ8PQ2L8|Dashinaw|9|9|0|0|0|
#GQQ0Q8QRR|spectazen|10|9|1|2|2|25:2:2:10
#GQRLCJPPP|jimmyNoCricket|11|9|1|0|0|30:0:0:10
#G998VUVCY|Ragnor|12|9|0|0|0|
#QUQ0RUG29|rinz|13|9|1|0|0|15:0:0:10
#GRJCLCC08|Anth0219|14|10|1|2|2|23:2:2:10
#R2YPVGPQL|BuzzerA|15|8|1|0|0|26:0:0:10
#GY8UPC9QL|BuzzerB|16|8|1|0|0|30:0:0:10
#GV9QCGVQ8|Broke Oak|17|8|0|0|0|
#GUVCL8980|Ell|18|8|0|0|0|
#GVP9LUJYV|Lorenzone31|19|8|1|0|0|19:0:0:10
#GCV8PCGRJ|P Frank|20|9|0|0|0|
#GL9P0J0JL|olo clash16|21|9|0|0|0|
#GV9LYVQCG|TyrantLeo|22|8|0|0|0|
#GUCYLJC0G|ak|23|8|1|0|0|3:0:0:12
#GQRPJR0UQ|boys|24|8|0|0|0|
#GR9UUYR2Q|IdkAidan|25|8|1|0|0|30:0:0:10
#QVCYYLQQJ|nate|26|8|1|0|0|30:0:0:10
#GVQGVJY80|rory|27|8|0|0|0|
#R2GPPJ220|das|28|7|1|0|0|30:0:0:10
#GUG9L9CGG|ragnorok2|29|8|0|0|0|
#GURQ8UYYU|sirawesomeman|30|7|0|0|0|
""", False, True),

("8QCRGJC22","12/9/25","Duisburg 47","30v30","""
#GQJUGLQRQ|stage6yo|1|13|1|3|3|30:3:3:13
#QJQGQQ000|Buzz|2|13|1|3|3|2:3:3:11
#QV9YYYPC2|BuzzBuzz|3|10|1|3|3|3:3:3:9
#R2LJCYYQP|Zak|4|9|0|0|0|
#GUC8829RR|BuzzBuzzBuzz|5|9|1|3|3|13:3:3:7
#R0RLQQYQG|Kite~|6|9|1|3|3|5:3:3:9
#GJCVLG9R8|Grouter|7|9|1|3|3|21:3:3:7
#GGLUGC9R0|idk|8|9|0|0|0|
#LVJ8PQ2L8|Dashinaw|9|9|1|3|3|7:3:3:8
#GQQ0Q8QRR|spectazen|10|9|1|3|3|9:3:3:8
#GQRLCJPPP|jimmyNoCricket|11|9|1|3|3|11:3:3:7
#QUQ0RUG29|rinz|12|9|1|3|3|8:3:3:8
#G998VUVCY|Ragnor|13|9|0|0|0|
#GRJCLCC08|Anth0219|14|10|1|3|3|4:3:3:9
#R2YPVGPQL|BuzzerA|15|8|1|3|3|15:3:3:7
#GY8UPC9QL|BuzzerB|16|8|1|3|3|19:3:3:6
#GV9QCGVQ8|Broke Oak|17|8|1|3|3|28:3:3:6
#GUVCL8980|Ell|18|8|0|0|0|
#GCV8PCGRJ|P Frank|19|9|0|0|0|
#GVP9LUJYV|Lorenzone31|20|8|1|3|3|20:3:3:6
#GL9P0J0JL|olo clash16|21|9|0|0|0|
#GUCYLJC0G|ak|22|8|1|1|1|6:1:1:9
#GV9LYVQCG|TyrantLeo|23|8|1|3|3|17:3:3:8
#GQRPJR0UQ|boys|24|8|0|0|0|
#GR9UUYR2Q|IdkAidan|25|8|1|3|3|12:3:3:7
#GVQGVJY80|rory|26|8|0|0|0|
#QVCYYLQQJ|nate|27|8|1|3|3|16:3:3:7
#GUG9L9CGG|ragnorok2|28|8|1|3|3|14:3:3:7
#R2GPPJ220|das|29|7|1|3|3|10:3:3:7
#GURQ8UYYU|sirawesomeman|30|7|0|0|0|
""", False, True),

("8QCQ0VUQ2","12/8/25","Rataje","30v30","""
#GQJUGLQRQ|stage6yo|1|13|1|3|3|4:3:3:11
#QJQGQQ000|Buzz|2|13|1|3|3|2:3:3:12
#QV9YYYPC2|BuzzBuzz|3|10|1|1|1|3:1:1:12
#R2LJCYYQP|Zak|4|9|0|0|0|
#GUC8829RR|BuzzBuzzBuzz|5|9|1|3|3|8:3:3:10
#R0RLQQYQG|Kite~|6|9|1|3|3|7:3:3:10
#GGLUGC9R0|idk|7|9|0|0|0|
#GQQ0Q8QRR|spectazen|8|9|1|3|3|10:3:3:9
#LVJ8PQ2L8|Dashinaw|9|9|1|3|3|21:3:3:8
#GQRLCJPPP|jimmyNoCricket|10|9|1|2|2|11:2:2:9
#GJCVLG9R8|Grouter|11|9|1|3|3|12:3:3:9
#QUQ0RUG29|rinz|12|9|1|3|3|13:3:3:8
#GRJCLCC08|Anth0219|13|10|1|3|3|17:3:3:8
#G998VUVCY|Ragnor|14|9|0|0|0|
#R2YPVGPQL|BuzzerA|15|8|1|3|3|14:3:3:8
#GY8UPC9QL|BuzzerB|16|8|1|3|3|16:3:3:8
#GUVCL8980|Ell|17|8|0|0|0|
#GV9QCGVQ8|Broke Oak|18|8|0|0|0|
#GCV8PCGRJ|P Frank|19|9|0|0|0|
#GL9P0J0JL|olo clash16|20|9|0|0|0|
#GUCYLJC0G|ak|21|8|0|0|0|
#GVP9LUJYV|Lorenzone31|22|8|1|3|3|19:3:3:8
#GV9LYVQCG|TyrantLeo|23|8|1|3|3|15:3:3:8
#GQRPJR0UQ|boys|24|8|0|0|0|
#GVQGVJY80|rory|25|8|0|0|0|
#GR9UUYR2Q|IdkAidan|26|8|1|2|2|20:2:2:8
#R2GPPJ220|das|27|7|1|0|0|19:0:0:8
#GUG9L9CGG|ragnorok2|28|8|0|0|0|
#QVCYYLQQJ|nate|29|8|1|2|2|23:2:2:9
#GURQ8UYYU|sirawesomeman|30|7|0|0|0|
""", False, True),

("8QCPQ2JVY","12/7/25","THE WARRIOSRS","30v30","""
#GQJUGLQRQ|stage6yo|1|13|1|3|3|5:3:3:14
#QJQGQQ000|Buzz|2|13|1|3|3|6:3:3:12
#QV9YYYPC2|BuzzBuzz|3|10|1|3|3|17:3:3:10
#R2LJCYYQP|Zak|4|9|0|0|0|
#GUC8829RR|BuzzBuzzBuzz|5|9|1|3|3|21:3:3:10
#GGLUGC9R0|idk|6|9|0|0|0|
#R0RLQQYQG|Kite~|7|9|1|3|3|7:3:3:13
#LVJ8PQ2L8|Dashinaw|8|9|1|3|3|28:3:3:5
#GQQ0Q8QRR|spectazen|9|9|1|3|3|20:3:3:10
#G998VUVCY|Ragnor|10|8|1|3|3|22:3:3:9
#GJCVLG9R8|Grouter|11|9|1|0|0|11:0:0:11
#QUQ0RUG29|rinz|12|9|1|3|3|23:3:3:9
#R2YPVGPQL|BuzzerA|13|8|1|3|3|29:3:3:3
#GY8UPC9QL|BuzzerB|14|8|1|3|3|30:3:3:4
#GQRLCJPPP|jimmyNoCricket|15|9|1|3|3|27:3:3:6
#GUVCL8980|Ell|16|8|0|0|0|
#GV9QCGVQ8|Broke Oak|17|8|1|3|3|15:3:3:10
#GCV8PCGRJ|P Frank|18|9|0|0|0|
#GL9P0J0JL|olo clash16|19|9|0|0|0|
#GUCYLJC0G|ak|20|8|0|0|0|
#GRJCLCC08|Anth0219|21|10|0|0|0|
#GV9LYVQCG|TyrantLeo|22|8|1|3|3|19:3:3:10
#GQRPJR0UQ|boys|23|8|0|0|0|
#GVP9LUJYV|Lorenzone31|24|8|1|3|3|26:3:3:7
#GVQGVJY80|rory|25|8|0|0|0|
#GR9UUYR2Q|IdkAidan|26|8|1|3|0|24:3:0:7
#R2GPPJ220|das|27|7|1|3|3|24:3:3:7
#GUG9L9CGG|ragnorok2|28|8|0|0|0|
#QVCYYLQQJ|nate|29|8|1|3|3|25:3:3:7
#GURQ8UYYU|sirawesomeman|30|7|0|0|0|
""", False, True),

("8QC2VJ8CR","12/6/25","๛♛ kíngš ♛³¹³๛","30v30","""
#GQJUGLQRQ|stage6yo|1|13|1|3|3|2:3:3:12
#QJQGQQ000|Buzz|2|13|1|3|3|3:3:3:11
#QV9YYYPC2|BuzzBuzz|3|10|1|3|3|7:3:3:10
#R2LJCYYQP|Zak|4|9|1|3|2|23:3:2:9
#GUC8829RR|BuzzBuzzBuzz|5|9|1|2|2|17:2:2:9
#GGLUGC9R0|idk|6|9|0|0|0|
#GQQ0Q8QRR|spectazen|7|9|1|2|2|11:2:2:10
#R0RLQQYQG|Kite~|8|9|1|1|1|8:1:1:10
#G998VUVCY|Ragnor|9|8|0|0|0|
#GJCVLG9R8|Grouter|10|8|0|0|0|
#LVJ8PQ2L8|Dashinaw|11|9|0|0|0|
#R2YPVGPQL|BuzzerA|12|8|1|1|1|22:1:1:9
#GY8UPC9QL|BuzzerB|13|8|1|2|2|24:2:2:9
#GQRLCJPPP|jimmyNoCricket|14|9|1|1|1|25:1:1:9
#GUVCL8980|Ell|15|8|0|0|0|
#GCV8PCGRJ|P Frank|16|9|0|0|0|
#GV9QCGVQ8|Broke Oak|17|8|1|0|0|17:0:0:9
#QUQ0RUG29|rinz|18|9|1|1|1|23:1:1:9
#GL9P0J0JL|olo clash16|19|9|0|0|0|
#GUCYLJC0G|ak|20|8|1|0|0|5:0:0:10
#GRJCLCC08|Anth0219|21|10|1|2|2|26:2:2:9
#GQRPJR0UQ|boys|22|8|0|0|0|
#GV9LYVQCG|TyrantLeo|23|8|0|0|0|
#GVP9LUJYV|Lorenzone31|24|8|1|1|1|28:1:1:9
#GVQGVJY80|rory|25|8|0|0|0|
#GR9UUYR2Q|IdkAidan|26|7|1|3|3|30:3:3:8
#R2GPPJ220|das|27|7|1|3|3|29:3:3:9
#GUG9L9CGG|ragnorok2|28|7|0|0|0|
#QVCYYLQQJ|nate|29|8|1|2|2|27:2:2:9
#GURQ8UYYU|sirawesomeman|30|7|0|0|0|
""", False, True),

("8QJVLPVV2","12/5/25","IRAN","30v30","""
#GQJUGLQRQ|stage6yo|1|13|1|3|3|2:3:3:13
#QJQGQQ000|Buzz|2|13|1|3|3|5:3:3:11
#QV9YYYPC2|BuzzBuzz|3|10|1|3|3|7:3:3:10
#R2LJCYYQP|Zak|4|9|1|2|2|15:2:2:9
#GUC8829RR|BuzzBuzzBuzz|5|9|1|3|3|14:3:3:9
#GGLUGC9R0|idk|6|9|0|0|0|
#GQQ0Q8QRR|spectazen|7|9|1|3|3|11:3:3:10
#R0RLQQYQG|Kite~|8|9|1|2|2|8:2:2:10
#G998VUVCY|Ragnor|9|8|0|0|0|
#GJCVLG9R8|Grouter|10|8|1|0|0|10:0:0:10
#LVJ8PQ2L8|Dashinaw|11|9|1|3|3|13:3:3:10
#R2YPVGPQL|BuzzerA|12|8|1|3|3|26:3:3:8
#GY8UPC9QL|BuzzerB|13|8|1|3|3|23:3:3:10
#GQRLCJPPP|jimmyNoCricket|14|8|1|3|3|24:3:3:10
#GUVCL8980|Ell|15|8|1|3|3|30:3:3:8
#GCV8PCGRJ|P Frank|16|9|0|0|0|
#GL9P0J0JL|olo clash16|17|9|0|0|0|
#GUCYLJC0G|ak|18|8|0|0|0|
#GV9QCGVQ8|Broke Oak|19|8|1|2|2|19:2:2:9
#GQRPJR0UQ|boys|20|8|0|0|0|
#GRJCLCC08|Anth0219|21|10|1|3|3|28:3:3:9
#GV9LYVQCG|TyrantLeo|22|8|0|0|0|
#QUQ0RUG29|rinz|23|9|1|3|3|27:3:3:8
#GVQGVJY80|rory|24|8|0|0|0|
#GVP9LUJYV|Lorenzone31|25|8|1|1|1|25:1:1:9
#GR9UUYR2Q|IdkAidan|26|7|1|0|0|26:0:0:8
#GUG9L9CGG|ragnorok2|27|7|0|0|0|
#R2GPPJ220|das|28|7|1|3|3|29:3:3:8
#QVCYYLQQJ|nate|29|8|1|0|0|23:0:0:10
#GURQ8UYYU|sirawesomeman|30|7|0|0|0|
""", False, True),

("8QJJURPPC","12/4/25","Solo Leveling","30v30","""
#GQJUGLQRQ|stage6yo|1|13|1|3|3|1:3:3:12
#QJQGQQ000|Buzz|2|13|1|3|3|2:3:3:10
#QV9YYYPC2|BuzzBuzz|3|10|1|3|3|4:3:3:10
#R2LJCYYQP|Zak|4|9|1|3|3|8:3:3:9
#GUC8829RR|BuzzBuzzBuzz|5|9|1|3|3|3:3:3:10
#GGLUGC9R0|idk|6|9|0|0|0|
#R0RLQQYQG|Kite~|7|9|1|2|2|7:2:2:9
#G998VUVCY|Ragnor|8|8|0|0|0|
#GJCVLG9R8|Grouter|9|8|0|0|0|
#R2YPVGPQL|BuzzerA|10|8|1|3|3|11:3:3:9
#GY8UPC9QL|BuzzerB|11|8|1|3|3|12:3:3:9
#LVJ8PQ2L8|Dashinaw|12|9|1|2|2|16:2:2:9
#GQRLCJPPP|jimmyNoCricket|13|8|1|3|3|17:3:3:9
#GQQ0Q8QRR|spectazen|14|9|1|3|3|15:3:3:9
#GUVCL8980|Ell|15|8|1|1|0|25:1:0:8
#GCV8PCGRJ|P Frank|16|9|0|0|0|
#GL9P0J0JL|olo clash16|17|9|0|0|0|
#GV9QCGVQ8|Broke Oak|18|8|1|2|2|18:2:2:9
#GUCYLJC0G|ak|19|8|1|0|0|28:0:0:8
#GQRPJR0UQ|boys|20|8|0|0|0|
#GV9LYVQCG|TyrantLeo|21|8|1|0|0|21:0:0:8
#GRJCLCC08|Anth0219|22|10|1|3|3|30:3:3:7
#QUQ0RUG29|rinz|23|8|1|2|2|24:2:2:8
#GVQGVJY80|rory|24|8|0|0|0|
#GVP9LUJYV|Lorenzone31|25|7|1|1|1|25:1:1:8
#GR9UUYR2Q|IdkAidan|26|7|1|1|1|28:1:1:8
#GUG9L9CGG|ragnorok2|27|7|0|0|0|
#R2GPPJ220|das|28|7|1|3|3|27:3:3:9
#QVCYYLQQJ|nate|29|8|1|1|1|29:1:1:9
#GURQ8UYYU|sirawesomeman|30|7|0|0|0|
""", False, True),

("256047147","12/2/25","SEIGE BREAKERS","40v40","""
#GQJUGLQRQ|stage6yo|1|13|2|4|4|1:1:1:14,20:3:3:8
#QJQGQQ000|Buzz|2|13|2|6|6|2:3:3:16,3:3:3:10
#QV9YYYPC2|BuzzBuzz|3|10|2|6|6|13:3:3:8,15:3:3:8
#R2LJCYYQP|Zak|4|9|2|6|6|4:3:3:9,5:3:3:9
#GUC8829RR|BuzzBuzzBuzz|5|9|2|6|6|7:3:3:9,6:3:3:9
#GGLUGC9R0|idk|6|9|1|3|1|36:3:1:7
#GUURLG2LP|sjbxhxhdbdjshz|7|9|1|0|0|17:0:0:8
#G998VUVCY|Ragnor|8|8|0|0|0|
#R0RLQQYQG|Kite~|9|8|2|6|6|14:3:3:8,16:3:3:8
#GJCVLG9R8|Grouter|10|8|2|5|4|17:2:1:8,19:3:3:8
#R09C8982R|lara|11|8|0|0|0|
#LVJ8PQ2L8|Dashinaw|12|8|2|4|4|11:3:3:8,10:1:1:8
#GY8UPC9QL|BuzzerB|13|8|2|6|5|10:3:2:8,12:3:3:8
#R2YPVGPQL|BuzzerA|14|8|2|6|6|8:3:3:8,9:3:3:8
#GUVCL8980|Ell|15|8|2|3|3|17:1:1:8,33:2:2:8
#GQQ0Q8QRR|spectazen|16|8|2|6|5|18:3:3:8,22:3:2:8
#GQRLCJPPP|jimmyNoCricket|17|8|2|5|5|21:2:2:8,34:3:3:8
#GCV8PCGRJ|P Frank|18|8|2|5|5|28:2:2:8,39:3:3:8
#GUCYLJC0G|ak|19|8|2|1|1|32:1:1:8,27:0:0:8
#GV0P2YPLV|harsh clan|20|8|0|0|0|
#GV9LYVQCG|TyrantLeo|21|8|2|6|6|24:3:3:8,26:3:3:8
#GURGL0ULJ|Dan_eilshadow|22|8|0|0|0|
#GRJCLCC08|Anth0219|23|10|2|4|4|23:3:3:8,29:1:1:8
#QUQ0RUG29|rinz|24|8|2|2|2|35:1:1:7,22:1:1:8
#GV9QCGVQ8|Broke Oak|25|8|2|6|6|27:3:3:8,25:3:3:9
#GVQGVJY80|rory|26|8|0|0|0|
#R2JPC2JVP|Hubi|27|8|1|0|0|29:0:0:8
#GR9UUYR2Q|IdkAidan|28|7|2|5|4|38:2:2:7,37:3:2:8
#GVP9LUJYV|Lorenzone31|29|7|2|4|1|33:2:0:8,29:2:1:8
#GUG9L9CGG|ragnorok2|30|7|0|0|0|
#QJL9ULYY0|high|31|7|2|5|3|36:2:2:7,38:3:1:7
#QCQ0CQQ0R|little boy ben|32|7|0|0|0|
#QVCYYLQQJ|nate|33|7|2|4|2|30:3:2:9,35:1:0:7
#GURQ8UYYU|sirawesomeman|34|7|2|5|3|35:3:2:7,32:2:1:8
#GUYQCJCQL|icyace|35|7|2|6|2|33:3:1:8,28:3:1:8
#LV9QR0YJY|Doakes|36|6|0|0|0|
#R2GPPJ220|das|37|6|2|3|3|30:1:1:9,31:2:2:8
#GL98VJQ8R|blackgamerxx5|38|6|2|1|0|38:0:0:7,37:1:0:8
#GVYJ8R9VC|Sky|39|7|2|4|1|39:3:0:8,37:1:1:8
#QJVURRYR0|dkanlee|40|5|2|3|3|40:3:3:7,38:0:0:7
""", False, False),

]

# ── Win/Loss/Draw results keyed by war ID ──
RESULTS = {
    "1231041122": "D",
    "1229043807": "D",
    "1227052751": "W",
    "1225042007": "D",
    "1223015446": "D",
    "1221015913": "D",
    "1219024610": "W",
    "1217025327": "W",
    "1215032250": "D",
    "1213030344": "D",
    "1211003424": "W",
    "820114173": "W",
    "719402180": "W",
    "619181109": "W",
    "519180327": "W",
    "419172478": "W",
    "319160253": "W",
    "219155192": "L",
    "1129221422": "D",
    "1127200608": "D",
    "1125200846": "W",
    "1123201408": "D",
    "1121173327": "W",
    "1119160822": "W",
    "1117154138": "D",
    "1114163847": "W",
    "1111162031": "W",
    "818204186": "L",
    "718183364": "L",
    "618181891": "L",
    "518154421": "L",
    "418130566": "L",
    "317292779": "L",
    "217291972": "L",
    "1029043913": "D",
    "1027050500": "W",
    "1025051354": "L",
    "1023050439": "W",
    "1021035126": "W",
    "1021042704": "W",
    "1019040017": "D",
    "1017041154": "D",
    "1014170912": "D",
    "1012003716": "W",
    "902075266": "L",
    "802074577": "W",
    "702062917": "W",
    "602055285": "W",
    "502045710": "W",
    "402045142": "W",
    "301483688": "W",
    "1001000758": "D",
    "928220126": "W",
    "926202729": "W",
    "924192801": "D",
    "922183721": "D",
    "922190757": "D",
    "920183413": "D",
    "918190141": "D",
    "916181639": "D",
    "913213125": "W",
    "911182747": "W",
    "916184486": "L",
    "816183517": "L",
    "716113575": "L",
    "616112755": "L",
    "516084463": "W",
    "416082224": "W",
    "316081555": "L",
    "901143328": "W",
    "830004145": "W",
    "828003619": "D",
    "825234552": "D",
    "823220656": "W",
    "821215142": "W",
    "819221340": "W",
    "817174715": "W",
    "815144515": "W",
    "812163503": "D",
    "916343138": "W",
    "816325997": "W",
    "716325035": "W",
    "616250231": "W",
    "515515985": "W",
    "415503649": "W",
    "315502671": "W",
    "731031148": "W",
    "729030815": "W",
    "727011602": "W",
    "723145722": "W",
    "720185212": "W",
    "718192347": "D",
    "714174606": "D",
    "716183637": "D",
    "714182316": "D",
    "712134433": "W",
    "917412071": "W",
    "817171029": "W",
    "717165433": "W",
    "617080473": "L",
    "517075682": "W",
    "417055717": "L",
    "317054832": "L",
    "630192719": "W",
    "628163519": "W",
    "626160035": "W",
    "2322270300": "W",
    "2222262133": "W",
    "2122211763": "W",
    "2022183188": "W",
    "1922165264": "W",
    "1821430171": "L",
    "1721425644": "W",
    "615011039": "W",
    "613010027": "W",
    "610230017": "W",
    "818082210": "W",
    "718011854": "W",
    "617554103": "W",
    "517551714": "W",
    "417523054": "W",
    '273131437': 'W',  # Friendj of wer
    '272906647': 'D',  # ⚡INDIAN KINGDOM
    '272696863': 'W',  # SARYAGAW
    '272454773': 'L',  # UNITY ID
    '272138237': 'W',  # INVADERS
    '271917758': 'W',  # Tyran
    '271683120': 'W',  # Aikatsu likes
    '271426618': 'W',  # GEMBOX PATCH
    '271225938': 'D',  # 12 DEC 2021
    '270965373': 'W',  # MiniMalizM
    '270475341': 'D',  # GOAT
    '270286010': 'W',  # Krasavchiki
    '270045813': 'W',  # Bangladesh kin
    '269790839': 'W',  # البارون
    '269536451': 'W',  # Bandung #1
    '269261532': 'W',  # КлАн НоГи
    '269062003': 'L',  # ASCEND
    '268804808': 'W',  # SUPREMACÍA
    '268539352': 'D',  # ENDZONE
    '268235660': 'W',  # The Nephalem
    '267804602': 'W',  # MABAR VIP
    '267573823': 'W',  # Infiniti Power
    # CWL current season
    '217372345': 'W',  # Bama Boyz (Round 1, 6/2/26)
    '317373071': 'L',  # The Microwave (Round 2, 6/3/26)
    # CWL — Buzzzzz 1st in both seasons
    '8Q0J0022Q': 'W', '8Q0G02CGY': 'W', '8Q0L0VR82': 'W', '8Q0P0CYLR': 'W',
    '8Q0882R82': 'W', '8Q0020RCC': 'W', '8LVUPY0R9': 'W',
    '8LGRLVYU9': 'W', '8LGQYCQQ2': 'W', '8LGY9RLGQ': 'W', '8LG98L2PC': 'W',
    '8LG0VRGUQ': 'W', '8LQUVPLJ9': 'W', '8LQCG02G9': 'W',

    # CWL historical seasons (defaulting to W — verify individual rounds)
    # CWL Mar 2026 — Buzzzzz
    '8LV88URGJ': 'W', '8LUVGV9C0': 'W', '8LUC82QYP': 'W', '8LUGGL2RU': 'W', '8LUL2CUV0': 'W', '8LU9QV89P': 'L', '8LU2822CG': 'W',
    # CWL Feb 2026 — Buzzzzz
    '8GJLRCP0V': 'W', '8GJPY8YVC': 'W', '8GJ2CJLGV': 'W', '8GRVLY9G2': 'W', '8GRJV2PVQ': 'W', '8GRGG9Q29': 'W', '8GRLVCCUR': 'W',
    # CWL Jan 2026 — Buzzzzz
    '8YUL00G92': 'W', '8YU9Q8QUQ': 'W', '8YU20V90Q': 'W', '8YCUGRVLC': 'W', '8YCJ8YG9R': 'W', '8YCQR0QVR': 'W', '8YCYRJ88Q': 'W',
    # CWL Dec 2025 — Buzzzzz
    '8QCCR22LC': 'L', '8QCRGJC22': 'W', '8QCQ0VUQ2': 'W', '8QCPQ2JVY': 'W', '8QC2VJ8CR': 'L', '8QJVLPVV2': 'L', '8QJJURPPC': 'L',

    # Regular wars (historical, pre-automation) — results pulled from ClashSpot
    '267347499': 'W',  # Aliens Worriors (3/28/26)
    '267055821': 'W',  # gubug indah 03 (3/25/26)
    '266778477': 'W',  # SCHIZO (3/23/26)
    '266578833': 'W',  # Tashkent (3/21/26)
    '266327958': 'W',  # pinoy as one (3/19/26)
    '266040827': 'D',  # patel 786 (3/17/26) — draw 120v120
    '265742304': 'L',  # FURIA NORTEÑA (3/14/26) — loss 134v135
    '265485251': 'W',  # BD KiNG (3/12/26)
    '265174591': 'W',  # kings of coc (3/2/26)
    '264897062': 'L',  # anonimous Tow (2/27/26) — loss 116v119
    '264566387': 'W',  # Thousand Dreams (2/25/26)
    '264276684': 'W',  # MYSTIC WORLD⭐ (2/23/26)
    '263971734': 'W',  # team clan (2/20/26)
    '263690262': 'W',  # Dinner Time (2/18/26)
    '263311736': 'L',  # Maratha (2/15/26) — loss 116v119
    '263021942': 'W',  # busted rubbers (2/13/26)
    '262763236': 'W',  # R D X. _ .BoYs (2/11/26)
    '262189798': 'L',  # DWARD ATTACK (1/31/26) — loss 102v105
    '261847187': 'W',  # Новичок (1/28/26)
    '261596216': 'W',  # FLoReS FamiLY (1/26/26)
    '261257081': 'W',  # ARGONAUTAS (1/23/26)
    '260987034': 'W',  # Sequoia (1/21/26)
    '260625502': 'W',  # bomers sekuat (1/18/26)
    '260355242': 'W',  # REVOOADA_011 (1/16/26)
    '260081904': 'D',  # apem berduri (1/14/26) — draw 103v103
    '259762375': 'W',  # KUCING_COMEL (1/12/26)
    '259198024': 'W',  # DRAGON 9070 (1/1/26)
    '258921956': 'L',  # TRIDEN (12/29/25) — loss 102v104
    '258419057': 'W',  # 紫禁之巅 (12/26/25)
    '258140750': 'W',  # DHARM HINDU (12/24/25)
    '257749150': 'W',  # شکست ناپذیر 2 (12/20/25)
    '257369163': 'W',  # Nine Eleven (12/18/25)
    '256975844': 'W',  # TECHNO (12/15/25)
    '256573235': 'W',  # ♡﷽♡ (12/13/25)
    '256047147': 'W',  # SEIGE BREAKERS (12/2/25)
}

def parse_atk_detail(raw_attacks, v2=False):
    """Parse attack detail string into list. v2: [defPos,rawStars,delta,defTH], v1: [defPos,stars]."""
    detail = []
    if not raw_attacks:
        return detail
    for pair in raw_attacks.split(','):
        p = pair.split(':')
        if v2 and len(p) == 4:
            detail.append([p[0], int(p[1]), int(p[2]), int(p[3])])
        elif len(p) >= 2:
            # v1 or partial — delta/defTH default to 0
            detail.append([p[0], int(p[1]), 0, 0])
    return detail

def parse_war(war_id, date, opp, size, raw, in_prog=False, cwl=False):
    players = {}
    for line in raw.strip().split('\n'):
        parts = line.split('|')
        if parts[0].startswith('#'):
            # ── V2 format: #tag|name|pos|TH|atk_count|raw_stars|net_stars|attacks ──
            if len(parts) < 7:
                continue
            tag      = parts[0]
            name     = parts[1]
            pos      = int(parts[2])
            th       = int(parts[3]) if parts[3] else 0
            atks     = int(parts[4])
            stars    = int(parts[5])
            net_stars= int(parts[6]) if parts[6] else stars
            atk_detail = parse_atk_detail(parts[7] if len(parts) > 7 else '', v2=True)
            players[tag] = {'p': pos, 'th': th, 'a': atks, 's': stars, 'ns': net_stars,
                            'atks': atk_detail, 'name': name}
        else:
            # ── V1 format: name|pos|atk_count|total_stars|attacks ──
            if len(parts) < 4:
                continue
            name = parts[0]
            pos  = int(parts[1])
            atks = int(parts[2])
            stars= int(parts[3])
            atk_detail = parse_atk_detail(parts[4] if len(parts) > 4 else '')
            players[name] = {'p': pos, 'a': atks, 's': stars, 'atks': atk_detail}
    return {
        'id': war_id,
        'date': date,
        'opp': opp,
        'size': size,
        'players': players,
        'in_prog': in_prog,
        'cwl': cwl,
        'result': RESULTS.get(war_id, '')
    }

wars = [parse_war(*b) for b in WAR_BLOCKS]

# ── Dedup wars (regular + CWL) split into prep + live/completed blocks ───────────────────
# The runner's startTime-derived war id can change between a round's prep day and its
# battle day, creating two WAR_BLOCKS for the same round. (date, opp) identifies a CWL
# round uniquely, so keep the most-advanced block: completed > has-attacks > prep.
def _war_rank(_w):
    _atks = sum(_pd.get('a', 0) for _pd in _w['players'].values())
    return (0 if _w['in_prog'] else 1, _atks)
_war_keep = {}
for _w in wars:
    _k = (_w['date'], _w['opp'], _w['cwl'])
    if _k not in _war_keep or _war_rank(_w) > _war_rank(_war_keep[_k]):
        _war_keep[_k] = _w
_seen_war_keys = set()
_deduped_wars = []
for _w in wars:
    _k = (_w['date'], _w['opp'], _w['cwl'])
    if _k in _seen_war_keys:
        continue
    _seen_war_keys.add(_k)
    _deduped_wars.append(_war_keep[_k])
wars = _deduped_wars

# Seed all_players:
# - Tag-keyed entries for players in PLAYER_TAGS (canonical for known members)
# - Name-keyed entries ONLY for ACTIVE members who have no tag yet
# This prevents duplicates when the same player appears both as a name (ACTIVE)
# and a tag (PLAYER_TAGS / v2 wars).
all_players = {}
_tagged_names = {n for n in PLAYER_TAGS.values() if n != 'DisplayName'}
for name in ACTIVE:
    if name not in _tagged_names:
        all_players[name] = {'active': True}
for tag, name in PLAYER_TAGS.items():
    if name == 'DisplayName': continue
    all_players[tag] = {'active': name in ACTIVE, 'name': name}

# Then add anyone else seen in wars (ex-members, historical players, etc.)
for w in wars:
    for key, data in w['players'].items():
        if key not in all_players:
            if key.startswith('#'):
                display = data.get('name', key)
                all_players[key] = {'active': display in ACTIVE, 'name': display}
            else:
                all_players[key] = {'active': key in ACTIVE}

# ── 60-day window ──
_today = datetime.now()
_cutoff = _today - timedelta(days=60)

def _parse_war_date(date_str):
    try:
        p = date_str.split('/')
        y = int(p[2]); y = y + 2000 if y < 100 else y
        return datetime(y, int(p[0]), int(p[1]))
    except Exception:
        return _today

# ── Canonical member key resolution (tag > name) ──
_name_to_tag = {name: tag for tag, name in PLAYER_TAGS.items()}

_members = {}
for _key, _info in all_players.items():
    if _key.startswith('#'):
        _name = _info.get('name', _key); _canonical = _key
    else:
        _name = _key; _canonical = _name_to_tag.get(_name, _name)
    if _canonical not in _members:
        _members[_canonical] = {
            'name': _name,
            'status': 'active' if _info.get('active', _name in ACTIVE) else 'left',
            'th': 0, 'cells': {}
        }

# Tags discovered from v2 war data for members not in PLAYER_TAGS
# (used in post-processing merge to unify name-keyed + tag-keyed entries)
_discovered_tags = {}

# ── Build wars_data + cells ──
_wars_data = []
for _war in wars:
    _is_v2 = any(k.startswith('#') for k in _war['players'].keys())
    _war_dt = _parse_war_date(_war['date'])
    _in_window = _war_dt >= _cutoff
    _rc = _war['result']
    _is_prep_war = _war['cwl'] and _war['in_prog'] and sum(pd.get('a', 0) for pd in _war['players'].values()) == 0
    if _is_prep_war:         _result = 'prep'
    elif _war['in_prog']:    _result = 'live'
    elif _rc == 'W':         _result = 'win'
    elif _rc == 'L':         _result = 'loss'
    elif _rc == 'D':         _result = 'draw'
    else:                    _result = 'draw'
    _dp = _war['date'].split('/')
    _date_disp = f"{_dp[0]}/{_dp[1]}" if len(_dp) >= 2 else _war['date']
    _wars_data.append({
        'id': _war['id'], 'date': _war['date'], 'disp': _date_disp, 'name': _war['opp'],
        'size': _war['size'], 'result': _result, 'cwl': _war['cwl'],
        'pending': _war['in_prog'], 'v2': _is_v2, 'inWindow': _in_window
    })
    _max_atk = 1 if _war['cwl'] else 2
    for _pkey, _pd in _war['players'].items():
        if _pkey.startswith('#'):
            _canonical = _pkey; _pname = _pd.get('name', _pkey)
        else:
            _canonical = _name_to_tag.get(_pkey, _pkey); _pname = _pkey
        if _canonical not in _members:
            _active = _pname in ACTIVE or _pkey in ACTIVE
            _members[_canonical] = {'name': _pname, 'status': 'active' if _active else 'left', 'th': 0, 'cells': {}}
        # Record newly-discovered name→tag mapping for post-processing merge
        if _pkey.startswith('#') and _pname not in _name_to_tag and _pname not in _discovered_tags:
            _discovered_tags[_pname] = _pkey
        if _is_v2 and _pd.get('th', 0) > 0 and _members[_canonical]['th'] == 0:
            _members[_canonical]['th'] = _pd['th']
        _used = _pd.get('a', 0)
        _atk_th = _pd.get('th', None) if _is_v2 else None
        if _war['in_prog'] and _used == 0:
            _members[_canonical]['cells'][_war['id']] = {'pending': True}; continue
        _attacks = []
        for _a in _pd.get('atks', []):
            try: _to = int(_a[0])
            except: _to = str(_a[0])
            _a_def_th = _a[3] if (len(_a) > 3 and _is_v2) else None
            _th_delta = (_a_def_th - _atk_th) if (_is_v2 and _a_def_th and _atk_th) else 0
            _atk_obj = {'to': _to, 'raw': _a[1], 'neu': _a[2]}
            if _is_v2:
                _atk_obj.update({'defTh': _a_def_th, 'delta': _th_delta, 'atkTh': _atk_th})
            _attacks.append(_atk_obj)
        _comp_raw = sum(_a['raw'] for _a in _attacks)
        _comp_net = sum(_a['neu'] for _a in _attacks) if _is_v2 else _comp_raw
        _cell = {
            'inWar': True, 'used': _used, 'max': _max_atk, 'attacks': _attacks,
            'cwl': _war['cwl'], 'missed': _max_atk - _used, 'v2': _is_v2,
            'rawStars': _comp_raw, 'netStars': _comp_net,
            'stars': _comp_net if _is_v2 else _comp_raw,
            'pos': _pd.get('p', '?')
        }
        if _atk_th is not None: _cell['atkTh'] = _atk_th
        _members[_canonical]['cells'][_war['id']] = _cell

# ── Merge name-keyed entries into tag-keyed entries for late-discovered members ──
# Some players were seeded by name (no tag in PLAYER_TAGS) but later appeared in v2
# wars under their tag — resulting in two separate entries. Merge them here:
# v1 war cells live in the name-keyed entry; v2 cells in the tag-keyed entry.
for _pname, _tag in _discovered_tags.items():
    _has_name = _pname in _members
    _has_tag  = _tag in _members
    if _has_name and _has_tag:
        _tm, _nm = _members[_tag], _members[_pname]
        for _wid, _cell in _nm['cells'].items():
            _tm['cells'].setdefault(_wid, _cell)  # don't overwrite v2 data
        if _nm.get('th', 0) > 0 and _tm.get('th', 0) == 0:
            _tm['th'] = _nm['th']
        del _members[_pname]
    elif _has_name:
        _members[_tag] = _members.pop(_pname)
        _members[_tag]['name'] = _pname

# ── Per-member aggregates (60-day window only, excl CWL + pending) ──
_in_window_set    = {_wd['id'] for _wd in _wars_data if _wd['inWindow'] and not _wd['pending'] and not _wd.get('cwl', False)}
_cwl_finished_set = {_wd['id'] for _wd in _wars_data if _wd['inWindow'] and not _wd['pending'] and _wd.get('cwl', False)}
_members_list = []
for _canonical, _member in _members.items():
    _pl = _el = _ms = _st = _us = _av = _sd = _ac = _di = _sa = _re = _rw = _nt = _v2a = 0
    # Collect window wars in newest-first order (WAR_BLOCKS order)
    _ww = [(_w, _member['cells'].get(_w['id']))
           for _w in wars
           if not _w['cwl'] and not _w['in_prog'] and _w['id'] in _in_window_set]
    # If member appears in any archived (out-of-window) war they predate the window
    # → all window wars are eligible. Otherwise find first appearance in window.
    _predates_window = any(
        _member['cells'].get(_w['id']) is not None
        for _w in wars
        if not _w['cwl'] and not _w['in_prog'] and _w['id'] not in _in_window_set
    )
    if _predates_window:
        _first_idx = len(_ww) - 1  # use all window wars
    else:
        _first_idx = next((i for i in range(len(_ww)-1, -1, -1)
                           if _ww[i][1] is not None and not _ww[i][1].get('pending')), None)
    if _first_idx is not None:
        for _war, _cell in _ww[:_first_idx + 1]:
            _el += 1  # all wars since member's first appearance
            if _cell is None or _cell.get('pending'): continue
            if _cell.get('used', 0) > 0: _pl += 1
            _ms += (1 if _cell.get('used', 0) == 0 else 0); _st += _cell.get('stars', 0)
            _us += _cell.get('used', 0); _av += _cell.get('max', 0)
            _rw += _cell.get('rawStars', 0); _nt += _cell.get('netStars', 0)
            for _a in (_cell.get('attacks', []) if _cell else []):
                if 'defTh' not in _a or _a['defTh'] is None: continue
                if _a.get('raw', 0) > 0 and _a.get('neu', 0) == 0: continue  # loot attack (got stars, contributed 0 new) — skip delta stats
                _d = _a.get('delta', 0); _sd += _d; _ac += 1; _v2a += 1
                if _d < 0: _di += 1
                elif _d > 0: _re += 1
                else: _sa += 1
    # CWL misses: excluded from participation/eligible but still count toward missed total
    for _war in wars:
        if not _war['cwl'] or _war['in_prog'] or _war['id'] not in _cwl_finished_set:
            continue
        _cell = _member['cells'].get(_war['id'])
        if _cell is None or _cell.get('pending'):
            continue  # not in this CWL round
        if _cell.get('used', 0) == 0:
            _ms += 1
    _pname = _member['name']
    _th_val = _member['th'] or PLAYER_TH.get(_pname, 0)  # API data first; PLAYER_TH as fallback only when API returns 0
    _cs_rank = _CS_RANK.get(_pname, 999)
    _members_list.append({
        'name': _pname, 'th': _th_val, 'thRank': _cs_rank, 'status': _member['status'],
        'cells': _member['cells'], 'played': _pl, 'eligible': _el, 'missed': _ms,
        'stars': _st, 'used': _us, 'available': _av,
        'participation': _pl / _el if _el else 0,
        'hitRate': _us / _av if _av else 0,
        'sumDelta': _sd, 'atkCount': _ac, 'dips': _di, 'same': _sa, 'reaches': _re,
        'wasted': 0, 'v2atks': _v2a, 'rawStars': _rw, 'netStars': _nt,
        'avgDelta': _sd / _ac if _ac else 0
    })

_archived_count = sum(1 for _wd in _wars_data if not _wd['inWindow'] and not _wd['pending'])
_meta = {
    'clanName': 'Buzzzzz', 'clanTag': '#2GGL80JL0', 'windowDays': 60,
    'windowLabel': f"{_cutoff.strftime('%-m/%-d')} – {_today.strftime('%-m/%-d/%y')}",
    'archivedWars': _archived_count,
    'updated': _today.strftime('%-m/%-d/%y'),
    'warEndISO': WAR_END_ISO,
}

print(f"// Players: {len(_members_list)}")
print(f"// Wars: {len(_wars_data)} ({sum(1 for w in _wars_data if w['inWindow'])} in window)")
print("DATA OK")

_wardata_json = json.dumps({'meta': _meta, 'wars': _wars_data, 'members': _members_list},
                           ensure_ascii=False, separators=(',', ':'))


_HTML = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>Buzzzzz War Tracker</title>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&family=Oswald:wght@400;500;600;700&display=swap" rel="stylesheet"/>
<style>
:root{
  --bg:#0a0d0a;--surface:#11150f;--surface2:#0d110c;--surface3:#161c14;
  --ink:#e8eee2;--muted:#8a9484;--faint:#5d655a;
  --line:#222a20;--line2:#2d362a;
  --star:#e3a92b;
  --full-bg:oklch(0.345 0.085 152);--full-tx:oklch(0.88 0.13 150);--full-bd:oklch(0.45 0.09 152);
  --part-bg:oklch(0.40 0.085 82);--part-tx:oklch(0.90 0.12 88);--part-bd:oklch(0.50 0.09 82);
  --miss-bg:oklch(0.40 0.145 28);--miss-tx:oklch(0.88 0.12 30);--miss-bd:oklch(0.52 0.16 28);
  --none-bg:#0e120d;--none-tx:#39402f;
  --live-bg:oklch(0.40 0.09 244);--live-tx:oklch(0.88 0.1 244);--live-bd:oklch(0.5 0.1 244);
  --reach-bg:oklch(0.40 0.09 244);--reach-tx:oklch(0.86 0.12 244);
  --dip-bg:oklch(0.43 0.11 56);--dip-tx:oklch(0.88 0.13 56);
  --accent:#e3a92b;
  --hf:'Oswald',sans-serif;--bf:'JetBrains Mono',monospace;--mf:'JetBrains Mono',monospace;
  --bg-grid:linear-gradient(var(--line) 1px,transparent 1px),linear-gradient(90deg,var(--line) 1px,transparent 1px);
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%}
body{background:var(--bg);color:var(--ink);font-family:var(--bf);-webkit-font-smoothing:antialiased;
     display:flex;flex-direction:column;overflow:hidden;
     background-image:var(--bg-grid);background-size:46px 46px}
.mono{font-family:var(--mf);font-variant-numeric:tabular-nums}
/* header */
header{flex:0 0 auto;display:flex;align-items:center;justify-content:space-between;gap:16px;
       padding:16px 22px;border-bottom:1px solid var(--line);flex-wrap:wrap;
       background:linear-gradient(180deg,var(--surface3),var(--surface))}
.brand{display:flex;align-items:center;gap:12px}
.crest{width:38px;height:38px;display:grid;place-items:center;font-weight:700;font-size:17px;
       background:transparent;border:1px solid var(--star);color:var(--star);
       font-family:'Oswald';clip-path:polygon(0 0,100% 0,100% 76%,76% 100%,0 100%)}
.brand h1{font-family:var(--hf);font-size:19px;font-weight:600;letter-spacing:1px;text-transform:uppercase;line-height:1;white-space:nowrap}
.brand .sub{font-size:12px;color:var(--muted);margin-top:3px;white-space:nowrap}
.cwl-nav{font-family:var(--hf);font-size:12px;font-weight:600;color:var(--accent);border:1px solid color-mix(in oklab,var(--accent) 45%,transparent);
          padding:4px 11px;border-radius:6px;text-decoration:none;letter-spacing:.06em;
          opacity:.8;transition:opacity .15s,border-color .15s;white-space:nowrap;align-self:center}
.cwl-nav:hover{opacity:1;border-color:var(--accent)}
.htools{display:flex;align-items:center;gap:18px}
.claninfo{text-align:right;font-size:12px;color:var(--muted);line-height:1.5;white-space:nowrap}
.claninfo b{color:var(--ink);font-weight:600}
/* strip */
.strip{flex:0 0 auto;display:inline-flex;gap:0;border-bottom:1px solid var(--line);background:var(--surface2)}
.kpi{padding:12px 22px;border-right:1px solid var(--line);display:flex;flex-direction:column;gap:3px;min-width:130px}
.kpi .k{font-size:10.5px;letter-spacing:.05em;text-transform:uppercase;color:var(--muted);font-weight:600;display:flex;gap:6px;align-items:center}
.kpi .v{font-family:var(--hf);font-size:26px;font-weight:600;line-height:1;letter-spacing:-.5px}
.kpi .u{font-size:11.5px;color:var(--faint)}
.kpi.alert .v{color:var(--miss-tx)}.kpi.alert .k{color:var(--miss-tx)}
.pelt{width:8px;height:8px;border-radius:2px}
/* controls */
.controls{flex:0 0 auto;display:flex;align-items:center;gap:16px;padding:11px 22px;border-bottom:1px solid var(--line);
          background:var(--surface);flex-wrap:wrap}
.cgroup{display:flex;align-items:center;gap:8px}
.clab{font-size:10.5px;letter-spacing:.05em;text-transform:uppercase;color:var(--faint);font-weight:600}
.seg{display:inline-flex;background:var(--surface2);border:1px solid var(--line2);border-radius:8px;padding:2px;gap:2px}
.seg button{border:0;background:transparent;font-family:var(--bf);font-size:12.5px;font-weight:500;color:var(--muted);
            padding:6px 11px;border-radius:6px;cursor:pointer;transition:.14s;white-space:nowrap}
.seg button:hover{color:var(--ink)}
.seg button[aria-pressed="true"]{background:var(--star);color:#1a1505;font-weight:600}
.spacer{flex:1 1 auto}
.legend{display:flex;align-items:center;gap:13px;flex-wrap:wrap}
.leg{display:flex;align-items:center;gap:6px;font-size:11.5px;color:var(--muted);white-space:nowrap}
/* ── Mobile control bar ────────────────────────────────── */
.mob-bar{display:none;flex:0 0 auto;align-items:center;gap:5px;padding:8px 12px;
         border-bottom:1px solid var(--line);background:var(--surface);flex-wrap:wrap}
.mctl{display:inline-flex;align-items:center;gap:3px;background:var(--surface2);
      border:1px solid var(--line2);border-radius:7px;padding:0 9px;height:32px;
      cursor:pointer;color:var(--ink);font-family:var(--bf);font-size:12px;
      font-weight:500;white-space:nowrap;text-decoration:none;transition:.12s;line-height:1}
.mctl:hover,.mctl:focus{border-color:var(--star);color:var(--star);outline:none}
.mctl-val{font-weight:600}
.mctl-chev{width:10px;height:10px;flex-shrink:0;color:var(--muted)}
.mctl-sep{flex:1 1 auto}
.mob-drop{display:none;position:fixed;background:var(--surface2);border:1px solid var(--line2);
          border-radius:10px;padding:5px;z-index:400;flex-direction:column;min-width:150px;
          box-shadow:0 6px 24px rgba(0,0,0,.5)}
.mob-drop.open{display:flex}
.mob-drop button{border:0;background:transparent;font-family:var(--bf);font-size:13px;
                 font-weight:500;color:var(--muted);padding:9px 14px;border-radius:7px;
                 cursor:pointer;text-align:left;white-space:nowrap;transition:.1s}
.mob-drop button:hover{color:var(--ink);background:var(--surface3)}
.mob-drop button.md-on{background:var(--star);color:#1a1505;font-weight:700}
/* participation under missed (mobile) */
.mpart{font-family:var(--mf);font-size:8px;color:var(--faint);margin-top:2px;display:none;line-height:1.2}
/* mobile legend bottom sheet */
.leg-sheet{display:none;position:fixed;bottom:0;left:0;right:0;background:var(--surface2);
           border-top:2px solid var(--line2);padding:14px 16px 20px;z-index:300;
           box-shadow:0 -4px 20px rgba(0,0,0,.5)}
.leg-sheet.open{display:block}
.leg-sheet .leg-title{font-size:10px;font-weight:700;letter-spacing:.07em;text-transform:uppercase;
                       color:var(--faint);margin-bottom:10px}
.leg-sheet .leg-items{display:flex;flex-wrap:wrap;gap:10px 18px}
.leg-sheet .leg-close{position:absolute;top:12px;right:14px;background:transparent;border:0;
                       color:var(--muted);font-size:18px;cursor:pointer;padding:4px;line-height:1}
.swatch{width:15px;height:15px;border-radius:4px;border:1px solid}
.swatch.full{background:var(--full-bg);border-color:var(--full-bd)}
.swatch.part{background:var(--part-bg);border-color:var(--part-bd)}
.swatch.miss{background:var(--miss-bg);border-color:var(--miss-bd)}
.swatch.live{background:var(--live-bg);border-color:var(--live-bd)}
.swatch.none{background:var(--none-bg);border-color:var(--line2)}
/* matrix */
.matrix{position:relative;flex:1 1 auto;min-height:0}
.scroll{position:absolute;inset:0;overflow:auto;background:var(--bg);scroll-behavior:smooth}
.scrbtn{display:inline-flex;align-items:center;justify-content:center;width:28px;height:28px;
        background:var(--surface2);border:1px solid var(--line2);border-radius:6px;
        color:var(--muted);cursor:pointer;transition:background .12s,color .12s,border-color .12s}
.scrbtn:hover:not([disabled]){background:var(--surface3);color:var(--star);border-color:var(--star)}
.scrbtn[disabled]{opacity:.3;pointer-events:none}
.scrbtn svg{width:13px;height:13px}
table{border-collapse:separate;border-spacing:0}
thead th{position:sticky;top:0;z-index:5}
/* war header */
th.wh{width:var(--warcol-w,80px);min-width:var(--warcol-w,80px);vertical-align:top;padding:8px 6px 9px;text-align:center;cursor:pointer;user-select:none;
      background:var(--surface2);border-right:1px solid var(--line);border-bottom:1px solid var(--line2)}
th.wh .whrow{display:flex;align-items:center;justify-content:center;gap:5px}
th.wh .wdate{font-family:var(--hf);font-weight:700;font-size:13px;color:var(--star);letter-spacing:-.2px}
th.wh .cwl{font-size:8px;font-weight:700;letter-spacing:.04em;color:var(--accent);border:1px solid var(--accent);
            padding:0 3px;border-radius:3px;line-height:1.4}
th.wh .wd{font-size:10px;color:var(--faint);margin-top:3px;font-family:var(--mf)}
th.wh .wnm{font-size:10.5px;color:var(--muted);margin-top:4px;font-weight:600;white-space:nowrap}
th.wh .wmeta{display:flex;align-items:center;justify-content:center;gap:4px;margin-top:5px}
th.wh .wsz{font-size:9px;color:var(--faint);font-family:var(--mf)}
th.wh .wres{font-size:8.5px;font-weight:700;letter-spacing:.03em;padding:1px 4px;border-radius:3px}
.wres.win{color:var(--full-tx);background:var(--full-bg)}
.wres.loss{color:var(--miss-tx);background:var(--miss-bg)}
.wres.draw{color:var(--muted);background:var(--surface3)}
.wres.live{color:var(--live-tx);background:var(--live-bg)}
.wres.prep{color:var(--muted);background:var(--surface3)}
th.wh:hover{background:color-mix(in oklab,var(--star) 8%,var(--surface2))}
th.wh.focused{background:color-mix(in oklab,var(--star) 18%,var(--surface2));box-shadow:inset 0 -2px 0 var(--star)}
th.wh.focused .wdate{color:var(--ink)}
th.wh.iscwl{background:color-mix(in oklab,var(--accent) 7%,var(--surface2))}
th.wh.archived{background:var(--surface2)!important}
th.wh.archived .wdate,th.wh.archived .cwl,th.wh.archived .wnm,th.wh.archived .wmeta,th.wh.archived .wd{opacity:.42}
/* archived column separator */
th.wh.arc-start{border-left:2px solid #4a3f2a!important}
td.cell.arc-start{border-left:2px solid #4a3f2a!important}
/* sticky corners */
th.pcorner,th.mcorner,th.dcorner{background:var(--surface2);border-bottom:1px solid var(--line2);vertical-align:bottom;
                      text-align:left;padding:10px 14px;z-index:7}
th.pcorner{left:0;width:190px;min-width:190px}
th.mcorner{left:190px;width:72px;min-width:72px;border-right:1px solid var(--line2);text-align:center;padding:10px 6px}
th.dcorner{left:262px;width:88px;min-width:88px;border-right:1px solid var(--line);text-align:center;padding:10px 6px}
th.pcorner .t,th.mcorner .t,th.dcorner .t{font-family:var(--hf);font-size:12px;font-weight:700;color:var(--star);text-transform:uppercase;letter-spacing:.04em}
th.pcorner .s,th.mcorner .s,th.dcorner .s{font-size:9px;color:var(--faint);margin-top:2px}
/* date range picker */
.drange{display:none;align-items:center;gap:7px;flex-wrap:wrap}
.drange.visible{display:flex}
.dinput{background:var(--surface2);border:1px solid var(--line2);border-radius:6px;color:var(--ink);
  font-family:var(--bf);font-size:11.5px;padding:5px 8px;cursor:pointer;color-scheme:dark;outline:none}
.dinput:focus{border-color:var(--star)}
.dsep{font-size:11px;color:var(--faint)}
.dapply{background:var(--star);color:#1a1505;border:0;font-family:var(--bf);font-weight:700;
  font-size:11.5px;padding:6px 12px;border-radius:6px;cursor:pointer;white-space:nowrap}
td.pcol,td.mcol,td.dcol{position:sticky;z-index:4;background:var(--surface);vertical-align:middle}
td.pcol{left:0;width:190px;min-width:190px;padding:8px 14px;border-right:1px solid var(--line);border-bottom:1px solid var(--line)}
td.mcol{left:190px;width:72px;min-width:72px;text-align:center;border-right:1px solid var(--line2);border-bottom:1px solid var(--line)}
td.dcol{left:262px;width:88px;min-width:88px;text-align:center;border-right:1px solid var(--line);border-bottom:1px solid var(--line);padding:4px 5px}
tr:hover td.pcol,tr:hover td.mcol,tr:hover td.dcol{background:var(--surface3)}
.pname{font-family:'Oswald';font-weight:500;font-size:14.5px;letter-spacing:.3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pmeta{display:flex;align-items:center;gap:7px;margin-top:3px}
.badge{font-size:9px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;padding:1px 5px;border-radius:4px}
.badge.active{color:var(--full-tx);background:var(--full-bg)}
.badge.left{color:var(--miss-tx);background:var(--miss-bg)}
.thbadge{font-size:9px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;padding:1px 5px;border-radius:4px;
         color:oklch(0.88 0.12 244);background:oklch(0.32 0.07 244)}
.pw{font-size:11px;color:var(--faint);font-family:var(--mf)}
.mval{display:inline-grid;place-items:center;min-width:26px;height:26px;padding:0 7px;border-radius:7px;
      font-family:var(--mf);font-weight:600;font-size:14px}
.mval.h0{color:var(--faint)}
.mval.h1{color:oklch(0.92 0.16 88);background:oklch(0.36 0.09 85)}
.mval.h2{color:oklch(0.90 0.18 48);background:oklch(0.38 0.13 44)}
.mval.h3{color:oklch(0.94 0.16 22);background:var(--miss-bg);border:1.5px solid var(--miss-bd)}
/* data cells */
td.cell{width:var(--warcol-w,80px);min-width:var(--warcol-w,80px);height:46px;text-align:center;border-right:1px solid var(--line);
        border-bottom:1px solid var(--line);padding:3px 4px;vertical-align:middle;transition:height .14s}
td.cell.full{background:var(--full-bg)}
td.cell.part{background:var(--part-bg)}
td.cell.miss{background:var(--miss-bg)}
td.cell.none{background:var(--none-bg)}
td.cell.live{background:var(--live-bg)}
td.cell.prep{background:var(--surface2)}
td.cell.archived{opacity:.42}
.cmain{display:flex;align-items:baseline;justify-content:center;gap:5px;line-height:1.1}
.cmain .ua{font-family:var(--mf);font-size:12px;color:var(--muted);font-weight:500}
.cmain .st{font-family:var(--mf);font-size:13.5px;font-weight:600;color:var(--star)}
td.cell.full .ua{color:var(--full-tx)}
td.cell.part .ua{color:var(--part-tx)}
.cmain .mx{font-family:var(--hf);font-size:11px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--miss-tx)}
td.cell.live .lv{font-size:10px;font-weight:700;letter-spacing:.05em;color:var(--live-tx)}
td.cell.prep .lv{font-size:10px;font-weight:700;letter-spacing:.05em;color:var(--muted)}
td.cell.none .dash{color:var(--none-tx);font-size:14px}
.cd{display:none;margin-top:3px;font-family:var(--mf);font-size:9.5px;color:var(--muted);line-height:1.4}
.ato{color:var(--faint);font-size:8px}
td.cell.miss .cd{color:var(--miss-tx)}
.cd .dd{font-weight:700}
.cd .dd.up{color:var(--reach-tx)}.cd .dd.dip{color:var(--dip-tx)}.cd .dd.even{color:var(--faint)}
.cdelta{display:none;gap:4px;justify-content:center;align-items:center;margin-top:4px;flex-wrap:wrap}
.dch{font-family:var(--mf);font-size:10px;font-weight:700;padding:1px 5px;border-radius:5px;line-height:1.4;letter-spacing:-.02em;vertical-align:middle}
.dch.up{color:var(--reach-tx);background:var(--reach-bg)}
.dch.dip{color:var(--dip-tx);background:var(--dip-bg)}
.dch.even{color:var(--muted);background:var(--surface3)}
.dch.na{color:var(--faint);background:transparent;opacity:.5;font-size:8.5px;font-weight:500;letter-spacing:0}
.clean{font-size:10px;color:var(--dip-tx);margin-left:2px;cursor:help}
.cd .raw{color:var(--faint)}.cd .zero{color:var(--dip-tx);font-weight:700}
th.wh .v2dot{width:5px;height:5px;border-radius:50%;background:var(--reach-tx);display:inline-block}
th.wh .v1tag{font-size:7.5px;font-weight:700;letter-spacing:.04em;color:var(--faint);opacity:.7}
.pdelta{display:none;align-items:center;gap:4px;margin-top:3px;font-family:var(--mf);font-size:9px;line-height:1;white-space:nowrap}
.pdelta span{display:inline-flex;align-items:center;line-height:1}
.pdlbl{font-size:8px;font-weight:700;letter-spacing:.05em;color:var(--faint);text-transform:uppercase;margin-right:1px}
.pnet{font-family:var(--hf);font-weight:700;font-size:11px;margin-left:3px}
table.view-delta td.cell{height:62px}
table.view-delta .cdelta{display:flex}
table.view-full td.cell{height:76px}
table.view-full .cd{display:block}
.scroll::-webkit-scrollbar{height:11px;width:11px}
.scroll::-webkit-scrollbar-thumb{background:var(--line2);border-radius:6px;border:3px solid var(--bg)}
.scroll::-webkit-scrollbar-thumb:hover{background:var(--faint)}
@media(max-width:720px){
  .strip{overflow-x:auto}
  header{padding:10px 14px;flex-direction:column;align-items:flex-start;gap:3px}
  .htools{width:100%}
  .claninfo{display:flex!important;flex-direction:row;flex-wrap:wrap;align-items:baseline;
            gap:1px 6px;text-align:left;font-size:10.5px;line-height:1.6}
  .claninfo>div+div::before{content:'·';margin-right:6px;color:var(--faint)}
  #schedLine{margin-top:0!important;font-size:10.5px}
  .controls{display:none}
  .mob-bar{display:flex}
  .kpi{padding:7px 14px;min-width:88px}
  .kpi .v{font-size:19px}
  .kpi .k{font-size:9px}
  .kpi .u{font-size:9.5px}
}
@media(max-width:560px){
  th.pcorner,td.pcol{width:108px;min-width:108px}th.pcorner{padding:8px 8px}td.pcol{padding:7px 8px}
  th.pcorner .s{display:none}
  th.mcorner,td.mcol{left:108px;width:46px;min-width:46px}th.mcorner .s{display:none}
  th.dcorner,td.dcol{display:none}
  .pdelta{display:flex}
  .pw{display:none}.mpart{display:block}
  .pname{font-size:13px}.pmeta{gap:5px}
  th.wh,td.cell{width:68px;min-width:68px}th.wh{padding:7px 4px 8px}
}
</style>
</head>
<body>
<header>
  <div class="brand">
    <div class="crest">B</div>
    <div>
      <h1>Buzzzzz War Tracker</h1>
      <div class="sub mono" id="subline"></div>
    </div>
  </div>
  <div class="htools">
    <div class="claninfo">
      <div><b id="memCount">—</b> · <span id="warCount">—</span></div>
      <div id="windowLine"></div>
      <div id="schedLine" style="font-size:11px;color:var(--faint);margin-top:1px"></div>
    </div>
  </div>
</header>
<section class="strip" id="strip"></section>
<div class="controls">
  <div class="cgroup"><span class="clab">Show</span>
    <div class="seg" id="filterSeg">
      <button data-f="active" aria-pressed="true">Active</button>
      <button data-f="all">Everyone</button>
      <button data-f="left">Left clan</button>
    </div>
  </div>
  <div class="cgroup"><span class="clab">Sort</span>
    <div class="seg" id="sortSeg">
      <button data-s="th" aria-pressed="true">TH Level</button>
      <button data-s="participation">Participation</button>
      <button data-s="missed">Most Missed</button>
      <button data-s="delta">TH &#916;</button>
      <button data-s="name">A–Z</button>
    </div>
  </div>
  <div class="cgroup"><span class="clab">Cells</span>
    <div class="seg" id="viewSeg">
      <button data-v="stars" aria-pressed="true">Stars</button>
      <button data-v="delta">TH &#916;</button>
      <button data-v="full">Detail</button>
    </div>
  </div>
  <div class="cgroup"><span class="clab">Window</span>
    <div class="seg" id="windowSeg">
      <button data-w="7">7d</button>
      <button data-w="30">30d</button>
      <button data-w="60" aria-pressed="true">60d</button>
      <button data-w="90">90d</button>
      <button data-w="all">All</button>
      <button data-w="custom">Custom…</button>
    </div>
  </div>
  <div class="cgroup drange" id="customRange">
    <input type="date" id="rangeStart" class="dinput"/>
    <span class="dsep">—</span>
    <input type="date" id="rangeEnd" class="dinput"/>
    <button class="dapply" id="applyRange">Apply</button>
  </div>
  <div class="spacer"></div>
  <div class="legend">
    <span class="leg"><span class="swatch full"></span>Both used</span>
    <span class="leg"><span class="swatch part"></span>1 of 2</span>
    <span class="leg"><span class="swatch miss"></span>Missed</span>
    <span class="leg"><span class="swatch none"></span>Not in war</span>
    <span class="leg" style="margin-left:4px"><span class="dch up" style="margin:0">&#9650;</span>Hit up</span>
    <span class="leg"><span class="dch dip" style="margin:0">&#9660;</span>Hit down</span>
    <span class="leg"><span class="clean" style="margin:0">&#8635;</span>Cleanup</span>
  </div>
  <a href="cwl.html" class="cwl-nav">CWL &#8599;</a>
  <div class="cgroup" style="gap:5px">
    <button class="scrbtn" id="scrollL" aria-label="Newer wars" disabled>
      <svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M11.5 3.5L6 9l5.5 5.5"/></svg>
    </button>
    <button class="scrbtn" id="scrollR" aria-label="Older wars">
      <svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M6.5 3.5L12 9l-5.5 5.5"/></svg>
    </button>
  </div>
</div>
<!-- Mobile control bar (hidden on desktop) -->
<div class="mob-bar" id="mobBar">
  <button class="mctl" id="mShow"><span class="mctl-val">Active</span><svg class="mctl-chev" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 4l4 4 4-4"/></svg></button>
  <button class="mctl" id="mSort"><span class="mctl-val">TH Level</span><svg class="mctl-chev" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 4l4 4 4-4"/></svg></button>
  <button class="mctl" id="mView"><span class="mctl-val">Stars</span><svg class="mctl-chev" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 4l4 4 4-4"/></svg></button>
  <button class="mctl" id="mWin"><span class="mctl-val">60d</span><svg class="mctl-chev" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 4l4 4 4-4"/></svg></button>
  <button class="mctl" id="mLeg">&#9432;</button>
  <a href="cwl.html" class="mctl">CWL &#8599;</a>
</div>
<!-- Shared mobile dropdown -->
<div class="mob-drop" id="mobDrop"></div>
<!-- Mobile: legend bottom sheet (fixed-position, outside controls) -->
<div class="leg-sheet" id="legSheet">
  <button class="leg-close" id="legClose">&#x2715;</button>
  <div class="leg-title">Legend</div>
  <div class="leg-items">
    <span class="leg"><span class="swatch full"></span>Both attacks used</span>
    <span class="leg"><span class="swatch part"></span>1 of 2 used</span>
    <span class="leg"><span class="swatch miss"></span>Missed both</span>
    <span class="leg"><span class="swatch none"></span>Not in war</span>
    <span class="leg"><span class="dch up" style="margin:0">&#9650;</span>Hit up TH</span>
    <span class="leg"><span class="dch dip" style="margin:0">&#9660;</span>Hit down TH</span>
    <span class="leg"><span class="clean" style="margin:0;font-size:13px">&#8635;</span>Cleanup atk</span>
  </div>
</div>
<div class="matrix">
  <div class="scroll">
    <table id="grid"><thead id="thead"></thead><tbody id="tbody"></tbody></table>
  </div>
</div>
<script>
window.WARDATA=__WARDATA_JSON__;
(function(){
  const D=window.WARDATA;
  D.filterMembers=function(list,key){
    if(key==='all')return list.slice();
    if(key==='left')return list.filter(m=>m.status==='left');
    return list.filter(m=>m.status==='active');
  };
  D.sortMembers=function(list,key,warId){
    const o=list.slice();
    switch(key){
      case'th':o.sort((a,b)=>{
        if(a.th>0&&b.th>0)return b.th-a.th||(a.thRank||999)-(b.thRank||999);
        if(a.th>0)return -1;if(b.th>0)return 1;
        return(a.thRank||999)-(b.thRank||999)||sortName(a.name).localeCompare(sortName(b.name));
      });break;
      case'participation':o.sort((a,b)=>b.played-a.played||sortName(a.name).localeCompare(sortName(b.name)));break;
      case'missed':o.sort((a,b)=>b.missed-a.missed||b.available-a.available||sortName(a.name).localeCompare(sortName(b.name)));break;
      case'delta':o.sort((a,b)=>(b.reaches-b.dips)-(a.reaches-a.dips)||(b.reaches+b.same+b.dips)-(a.reaches+a.same+a.dips)||sortName(a.name).localeCompare(sortName(b.name)));break;
      case'name':o.sort((a,b)=>sortName(a.name).localeCompare(sortName(b.name)));break;
      case'warfocus':o.sort((a,b)=>{
        const ca=a.cells[warId]||null, cb=b.cells[warId]||null;
        const rank=c=>{if(!c)return 0;if(c.pending)return 1;if(c.used===0)return 2;return 3;};
        const ra=rank(ca),rb=rank(cb);
        if(ra!==rb)return rb-ra;
        if(ra===3)return(cb.stars||0)-(ca.stars||0);
        return sortName(a.name).localeCompare(sortName(b.name));
      });break;
      default:o.sort((a,b)=>{
        if(a.th>0&&b.th>0)return b.th-a.th||(a.thRank||999)-(b.thRank||999);
        if(a.th>0)return -1;if(b.th>0)return 1;
        return(a.thRank||999)-(b.thRank||999)||sortName(a.name).localeCompare(sortName(b.name));
      });
    }
    return o;
  };
  D._parseDate=function(s){const[m,d,y]=s.split('/').map(Number);return new Date(2000+y,m-1,d);};
  D.setRange=function(mode,cs,ce){
    // mode: number of days (60), 'all', or 'custom' (requires cs/ce Date objects)
    const now=new Date();
    D.wars.forEach(w=>{
      if(w.pending){w.inWindow=true;return;}
      const wd=D._parseDate(w.date);
      if(mode==='all')w.inWindow=true;
      else if(mode==='custom'&&cs&&ce)w.inWindow=wd>=cs&&wd<=ce;
      else w.inWindow=wd>=new Date(now-Number(mode)*864e5);
    });
    // Recompute all member stats for the new range
    const inIds=new Set(D.wars.filter(w=>w.inWindow).map(w=>w.id));
    const allReg=D.wars.filter(w=>!w.cwl&&!w.pending);
    const inReg=allReg.filter(w=>inIds.has(w.id));
    const preReg=allReg.filter(w=>!inIds.has(w.id));
    const inCwl=D.wars.filter(w=>w.cwl&&!w.pending&&inIds.has(w.id));
    D.members.forEach(m=>{
      let pl=0,el=0,ms=0,st=0,us=0,av=0,sd=0,ac=0,di=0,sa=0,re=0,rw=0,nt=0;
      const predates=preReg.some(w=>m.cells[w.id]!=null);
      const ww=inReg.map(w=>({w,cell:m.cells[w.id]||null}));
      let fi=predates?ww.length-1:null;
      if(!predates)for(let i=ww.length-1;i>=0;i--){if(ww[i].cell&&!ww[i].cell.pending){fi=i;break;}}
      if(fi!==null)for(let i=0;i<=fi;i++){
        const{cell}=ww[i];el++;
        if(!cell||cell.pending)continue;
        if(cell.used>0)pl++;else ms++;
        st+=cell.stars||0;us+=cell.used||0;av+=cell.max||0;
        rw+=cell.rawStars||0;nt+=cell.netStars||0;
        (cell.attacks||[]).forEach(a=>{
          if(!a.defTh)return;
          if((a.raw||0)>0&&(a.neu||0)===0)return; // loot attack
          const d=a.delta||0;sd+=d;ac++;
          if(d<0)di++;else if(d>0)re++;else sa++;
        });
      }
      inCwl.forEach(w=>{const c=m.cells[w.id];if(c&&!c.pending&&c.used===0)ms++;});
      m.played=pl;m.eligible=el;m.missed=ms;m.stars=st;
      m.used=us;m.available=av;m.rawStars=rw;m.netStars=nt;
      m.participation=el?pl/el:0;m.hitRate=av?us/av:0;
      m.sumDelta=sd;m.atkCount=ac;m.dips=di;m.same=sa;m.reaches=re;m.avgDelta=ac?sd/ac:0;
    });
  };
  D.summary=function(list){
    const n=list.length||1;
    return{
      count:list.length,
      totalMissed:list.reduce((s,m)=>s+m.missed,0),
      avgParticipation:list.reduce((s,m)=>s+m.participation,0)/n,
      cleanCount:list.filter(m=>m.missed===0).length,
      warsInWindow:D.wars.filter(w=>w.inWindow&&!w.pending).length,
      sumDelta:list.reduce((s,m)=>s+m.sumDelta,0),
      atkCount:list.reduce((s,m)=>s+m.atkCount,0),
      dips:list.reduce((s,m)=>s+m.dips,0),
      same:list.reduce((s,m)=>s+m.same,0),
      reaches:list.reduce((s,m)=>s+m.reaches,0),
      rawStars:list.reduce((s,m)=>s+m.rawStars,0),
      netStars:list.reduce((s,m)=>s+m.netStars,0),
      v2Wars:D.wars.filter(w=>w.v2&&w.inWindow&&!w.pending).length,
      get avgDelta(){return this.atkCount?this.sumDelta/this.atkCount:0;}
    };
  };
})();
</script>
<script>
function stripEmoji(s){return s.replace(/[^\x20-\x7E\xC0-ɏ]+/g,'').trim();}
function sortName(n){return stripEmoji(n);}
(function(){
  const D=window.WARDATA;
  const state={filter:'active',sort:'th',view:'stars',warFocus:null,windowMode:'60'};
  const pct=x=>Math.round(x*100)+'%';
  const RES={win:'WIN',loss:'LOSS',draw:'DRAW',live:'LIVE',prep:'PREP'};
  function heat(n){return n===0?'h0':(n<=2?'h1':(n<=4?'h2':'h3'));}
  function renderStrip(list){
    // equalise KPI box widths after render so both are the same size
    requestAnimationFrame(()=>{
      const ks=[...document.querySelectorAll('.kpi')];
      ks.forEach(k=>k.style.width='');
      const mx=Math.max(...ks.map(k=>k.offsetWidth));
      ks.forEach(k=>k.style.width=mx+'px');
    });
    const s=D.summary(list);
    const _tot=s.atkCount||1;
    const _pct=x=>Math.round(x/_tot*100)+'%';
    const items=[
      {k:'Wars missed',v:s.totalMissed,u:(s.count-s.cleanCount)+' member'+(s.count-s.cleanCount!==1?'s':'')+' affected',alert:s.totalMissed>0,c:'var(--miss-tx)'},
      {k:'Atk Higher TH',v:_pct(s.reaches),u:s.reaches+' attacks · excl. CWL',c:'var(--reach-tx)'},
      {k:'Atk Same TH',v:_pct(s.same),u:s.same+' attacks · excl. CWL',c:'var(--faint)'},
      {k:'Atk Lower TH',v:_pct(s.dips),u:s.dips+' attacks · excl. CWL',c:'var(--dip-tx)'},
    ];
    document.getElementById('strip').innerHTML=items.map(it=>
      '<div class="kpi'+(it.alert?' alert':'')+'"><div class="k"><span class="pelt" style="background:'+it.c+'"></span>'+it.k+'</div>'+
      '<div class="v mono">'+it.v+'</div><div class="u">'+it.u+'</div></div>'
    ).join('');
  }
  // Mutable: updates whenever window range changes
  let arcStartIdx=D.wars.findIndex(w=>!w.inWindow&&!w.pending);
  function updateWindowLabels(mode,cs,ce){
    const inW=D.wars.filter(w=>w.inWindow&&!w.pending);
    document.getElementById('warCount').textContent=inW.length+' wars in window';
    let winLabel,missedLabel;
    const fmt=d=>(d.getMonth()+1)+'/'+d.getDate();
    if(mode==='all'){winLabel='All time';missedLabel='all time';}
    else if(mode==='custom'&&cs&&ce){
      winLabel=fmt(cs)+' – '+fmt(ce)+'/'+String(ce.getFullYear()).slice(-2);
      missedLabel='custom range';
    }else{
      const now=new Date(),cut=new Date(now-Number(mode)*864e5);
      winLabel=fmt(cut)+' – '+fmt(now)+'/'+String(now.getFullYear()).slice(-2);
      missedLabel=mode+'d';
    }
    document.getElementById('windowLine').textContent=winLabel;
    const ms=document.querySelector('th.mcorner .s');if(ms)ms.textContent=missedLabel;
    arcStartIdx=D.wars.findIndex(w=>!w.inWindow&&!w.pending);
  }
  function renderHead(){
    let h='<tr><th class="pcorner"><div class="t">Player</div><div class="s">Participation excl. CWL</div></th>'+
           '<th class="mcorner"><div class="t">Missed</div><div class="s">60 days</div></th>'+
           '<th class="dcorner"><div class="t">TH &#916;</div><div class="s">excl. CWL + cleanup</div></th>';
    D.wars.forEach((w,i)=>{
      const arcCls=(i===arcStartIdx)?' arc-start':'';
      h+='<th class="wh'+(w.cwl?' iscwl':'')+(w.inWindow?'':' archived')+arcCls+'" data-wid="'+w.id+'">' +
        '<div class="whrow"><span class="wdate">'+(w.disp||w.date)+'</span>' +
        (w.cwl?'<span class="cwl">CWL</span>':'')+'</div>'+
        '<div class="wnm" title="'+w.name+'">'+w.name+'</div>'+
        '<div class="wmeta"><span class="wsz">'+w.size+'</span><span class="wres '+w.result+'">'+RES[w.result]+'</span></div>'+
      '</th>';
    });
    document.getElementById('thead').innerHTML=h+'</tr>';
  }
  function dCls(d){return d>0?'up':(d<0?'dip':'even');}
  function dTxt(d){return d>0?'+'+d:(d<0?'−'+Math.abs(d):'=0');}
  function dArrow(d){return d>0?'▲':(d<0?'▼':'=');}
  function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');}
  function cellHtml(w,c){
    const arcCls=(D.wars.indexOf(w)===arcStartIdx)?' arc-start':'';
    if(c==null)return'<td class="cell none'+arcCls+'"><span class="dash">·</span></td>';
    if(c.pending){const isPrep=w.result==='prep';return'<td class="cell '+(isPrep?'prep':'live')+arcCls+'"><span class="lv">'+(isPrep?'PREP':'PENDING')+'</span></td>';}
    const archivedCls=w.inWindow?'':' archived';
    const cwlCls=w.cwl?' iscwl':'';
    if(c.used===0){
      return'<td class="cell miss'+cwlCls+archivedCls+arcCls+'" title="'+esc(w.name)+' — missed '+c.max+' attack'+(c.max>1?'s':'')+'">' +
        '<div class="cmain"><span class="ua">0/'+c.max+'</span><span class="mx">miss</span></div>'+
        '<div class="cdelta"></div><div class="cd">no attacks used</div></td>';
    }
    const cls=c.used<c.max?'part':'full';
    const overlap=c.v2&&c.rawStars>c.stars;
    const starHtml='<span class="st">'+c.stars+'★</span>'+(overlap?'<span class="clean" title="'+c.rawStars+'★ raw → '+c.stars+'★ net">↻</span>':'');
    const _sig=c.v2?c.attacks.filter(a=>!((a.raw||0)>0&&(a.neu||0)===0)):[];
    const _hasLoot=c.v2&&_sig.length<c.attacks.length;
    const _chips=_sig.map(a=>'<span class="dch '+dCls(a.delta)+'">'+dArrow(a.delta)+(a.delta?dTxt(a.delta):'')+' </span>').join('');
    const chips=c.v2
      ?(_chips||(_hasLoot?'<span class="dch even" title="All attacks were loot hits on maxed bases" style="font-size:8.5px;opacity:.8">loot</span>':''))
      :'<span class="dch na">no TH</span>';
    const dets=c.attacks.map(a=>{
      if(c.v2){
        const newTxt=a.neu===0?'<span class="zero">0 new</span>':(a.neu+'★ new');
        const rawNote=a.raw>a.neu?' <span class="raw">of '+a.raw+'</span>':'';
        return'#'+c.pos+' <span class="ato">›</span> #'+a.to+' vs TH'+a.defTh+' · '+newTxt+rawNote;
      }
      return'#'+c.pos+' <span class="ato">›</span> #'+a.to+' · '+a.raw+'★';
    }).join('<br>');
    const title=c.v2
      ?esc(w.name)+' (v2) — '+c.used+'/'+c.max+' · '+c.stars+'★ net/'+c.rawStars+'★ raw'
      :esc(w.name)+' (v1) — '+c.used+'/'+c.max+' · '+c.rawStars+'★';
    return'<td class="cell '+cls+cwlCls+archivedCls+arcCls+(overlap?' hasclean':'')+'" title="'+title+'">' +
      '<div class="cmain"><span class="ua">'+c.used+'/'+c.max+'</span>'+starHtml+'</div>'+
      '<div class="cdelta">'+chips+'</div>'+
      '<div class="cd">'+dets+'</div></td>';
  }
  function deltaColHtml(m){
    const tot=m.reaches+m.same+m.dips;
    if(!tot)return'<span style="color:var(--faint);font-size:13px">—</span>';
    const net=m.reaches-m.dips;
    const netTxt=net>0?'+'+net:(net<0?'−'+Math.abs(net):'0');
    const netClr=net>0?'var(--reach-tx)':(net<0?'var(--dip-tx)':'var(--faint)');
    return'<div style="font-family:var(--mf);font-size:9.5px;line-height:1;white-space:nowrap;display:flex;align-items:center;justify-content:center;gap:4px;margin-bottom:3px">'+
      '<span style="color:var(--reach-tx);display:inline-flex;align-items:center">▲'+m.reaches+'</span>'+
      '<span style="color:var(--muted);display:inline-flex;align-items:center">&#61;'+m.same+'</span>'+
      '<span style="color:var(--dip-tx);display:inline-flex;align-items:center">▼'+m.dips+'</span></div>'+
      '<div style="font-family:var(--hf);font-size:14px;font-weight:700;line-height:1;color:'+netClr+'">'+netTxt+'</div>';
  }
  // Compact inline delta for mobile (shown inside pcol when dcol is hidden)
  function deltaInlineHtml(m){
    const tot=m.reaches+m.same+m.dips;
    if(!tot)return'';
    const net=m.reaches-m.dips;
    const netTxt=net>0?'+'+net:(net<0?'−'+Math.abs(net):'0');
    const netClr=net>0?'var(--reach-tx)':(net<0?'var(--dip-tx)':'var(--faint)');
    return'<div class="pdelta"><span class="pdlbl">TH&#916;</span>'+
      '<span style="color:var(--reach-tx)">&#9650;'+m.reaches+'</span>'+
      '<span style="color:var(--muted)">&#61;'+m.same+'</span>'+
      '<span style="color:var(--dip-tx)">&#9660;'+m.dips+'</span>'+
      '<span class="pnet" style="color:'+netClr+'">'+netTxt+'</span>'+
      '</div>';
  }
  function renderBody(list){
    document.getElementById('tbody').innerHTML=list.map(m=>{
      let r='<tr>';
      r+='<td class="pcol"><div class="pname" title="'+esc(m.name)+'">'+esc(stripEmoji(m.name))+'</div>'+
        '<div class="pmeta"><span class="badge '+m.status+'">'+(m.status==='left'?'Left':'Active')+'</span>'+
        (m.th?'<span class="thbadge">TH'+m.th+'</span>':'')+
        (m.status==='active'?'<span class="pw">'+m.played+'/'+m.eligible+' <span class="wlbl">wars</span></span>':'')+
        '</div>'+deltaInlineHtml(m)+'</td>';
      r+='<td class="mcol"><span class="mval mono '+heat(m.missed)+'">'+m.missed+'</span>'+
        (m.status==='active'?'<div class="mpart">'+m.played+'/'+m.eligible+'</div>':'')+
        '</td>';
      r+='<td class="dcol">'+deltaColHtml(m)+'</td>';
      D.wars.forEach(w=>{r+=cellHtml(w,m.cells[w.id]||null);});
      return r+'</tr>';
    }).join('');
  }
  function render(){
    let list=D.filterMembers(D.members,state.filter);
    list=state.warFocus?D.sortMembers(list,'warfocus',state.warFocus):D.sortMembers(list,state.sort);
    renderStrip(list);
    renderBody(list);
    const g=document.getElementById('grid');
    g.classList.remove('view-stars','view-delta','view-full');
    g.classList.add('view-'+state.view);
    document.querySelectorAll('th.wh').forEach(th=>th.classList.toggle('focused',th.dataset.wid===state.warFocus));
    const sub=document.querySelector('th.pcorner .s');
    if(sub)sub.textContent=state.warFocus?'Click war again to clear':'Participation excl. CWL';
  }
  function wireSeg(id,key,attr,onchange){
    const seg=document.getElementById(id);
    seg.addEventListener('click',e=>{
      const b=e.target.closest('button');if(!b)return;
      state[key]=b.dataset[attr];
      [...seg.children].forEach(c=>c.setAttribute('aria-pressed',c===b));
      if(onchange)onchange();
      render();
    });
  }
  const meta=D.meta;
  document.getElementById('subline').textContent=meta.clanTag;
  (function showSchedule(){
    const RUNNER_LAG=3*60*1000; // ~7 min: cron trigger → API fetch → commit → Netlify deploy
    const now=new Date();
    // 3-hourly cron: fires at UTC 0,3,6,9,12,15,18,21 (0 */3 * * *)
    const nextSlot=(Math.floor(now.getUTCHours()/3)+1)*3;
    let cronNext=new Date(Date.UTC(now.getUTCFullYear(),now.getUTCMonth(),now.getUTCDate(),nextSlot,0,0));
    // If war is ending before next cron, use that time instead
    const warEndISO=meta.warEndISO||'';
    let est=new Date(cronNext.getTime()+RUNNER_LAG);
    if(warEndISO){
      const warEnd=new Date(warEndISO);
      const smartEst=new Date(warEnd.getTime()+3*60*1000+RUNNER_LAG);
      if(smartEst>now&&smartEst<est)est=smartEst;
    }
    const el=document.getElementById('schedLine');
    if(el)el.textContent='Est. next update: '+est.toLocaleTimeString([],{hour:'numeric',minute:'2-digit'});
  })();
  document.getElementById('memCount').textContent=D.members.filter(m=>m.status==='active').length+' active';
  document.getElementById('warCount').textContent=D.wars.filter(w=>w.inWindow&&!w.pending).length+' wars in window';
  document.getElementById('windowLine').textContent=meta.windowLabel;
  wireSeg('filterSeg','filter','f');
  wireSeg('sortSeg','sort','s',()=>{state.warFocus=null;});
  wireSeg('viewSeg','view','v');
  // Window range controls
  (function(){
    const wseg=document.getElementById('windowSeg');
    const crange=document.getElementById('customRange');
    if(!wseg)return;
    wseg.addEventListener('click',e=>{
      const b=e.target.closest('button');if(!b)return;
      const w=b.dataset.w;
      [...wseg.children].forEach(c=>c.setAttribute('aria-pressed',c===b));
      if(w==='custom'){crange.classList.add('visible');return;}
      crange.classList.remove('visible');
      state.windowMode=w;
      D.setRange(w==='all'?'all':Number(w));
      // Update arcStartIdx before renderHead so arc-start border lands on the right column
      arcStartIdx=D.wars.findIndex(war=>!war.inWindow&&!war.pending);
      renderHead();
      // Update labels after renderHead so th.mcorner .s exists and stays updated
      updateWindowLabels(w);
      render();
      // Reset scroll to left edge so war columns are visible, then refresh nav buttons
      scrollEl.scrollLeft=0;
      updateNav();
    });
    const applyBtn=document.getElementById('applyRange');
    if(applyBtn)applyBtn.addEventListener('click',()=>{
      const sv=document.getElementById('rangeStart').value;
      const ev=document.getElementById('rangeEnd').value;
      if(!sv||!ev)return;
      // date input gives YYYY-MM-DD; parse carefully to avoid timezone shift
      const [sy,sm,sd]=sv.split('-').map(Number);
      const [ey,em,ed]=ev.split('-').map(Number);
      const cs=new Date(sy,sm-1,sd),ce=new Date(ey,em-1,ed,23,59,59);
      state.windowMode='custom';
      D.setRange('custom',cs,ce);
      arcStartIdx=D.wars.findIndex(war=>!war.inWindow&&!war.pending);
      renderHead();
      updateWindowLabels('custom',cs,ce);
      render();
      scrollEl.scrollLeft=0;
      updateNav();
    });
  })();
  renderHead();
  document.getElementById('thead').addEventListener('click',e=>{
    const th=e.target.closest('th.wh');if(!th)return;
    const wid=th.dataset.wid;
    state.warFocus=(state.warFocus===wid)?null:wid;
    render();
  });
  (function normalizeColWidths(){
    const ths=[...document.querySelectorAll('th.wh')];
    if(!ths.length)return;
    ths.forEach(th=>{th.style.width='max-content';});
    const maxW=Math.ceil(Math.max(...ths.map(th=>th.offsetWidth)));
    ths.forEach(th=>{th.style.width='';});
    document.documentElement.style.setProperty('--warcol-w',maxW+'px');
  })();
  render();
  const scrollEl=document.querySelector('.scroll');
  const btnL=document.getElementById('scrollL');
  const btnR=document.getElementById('scrollR');
  function updateNav(){
    const maxL=scrollEl.scrollWidth-scrollEl.clientWidth;
    const noOverflow=maxL<=4;
    const atLeft=scrollEl.scrollLeft<=4;
    const atRight=scrollEl.scrollLeft>=maxL-4;
    btnL.style.display=noOverflow?'none':'';
    btnR.style.display=noOverflow?'none':'';
    btnL.disabled=atLeft;
    btnR.disabled=atRight;
  }
  function pageScroll(dir){scrollEl.scrollBy({left:dir*Math.max(240,scrollEl.clientWidth-290),behavior:'smooth'});}
  btnL.addEventListener('click',()=>pageScroll(-1));
  btnR.addEventListener('click',()=>pageScroll(1));
  scrollEl.addEventListener('scroll',updateNav,{passive:true});
  window.addEventListener('resize',updateNav);
  window.addEventListener('keydown',e=>{
    if(e.target.closest&&e.target.closest('input,[contenteditable]'))return;
    if(e.key==='ArrowRight')pageScroll(1);
    else if(e.key==='ArrowLeft')pageScroll(-1);
  });
  updateNav();

  // ── Mobile control bar ─────────────────────────────────────────────────────
  (function(){
    const drop=document.getElementById('mobDrop');
    const sheet=document.getElementById('legSheet');
    const legClose=document.getElementById('legClose');
    let activeBtn=null;
    // Config: each button maps to a desktop seg
    const cfg={
      mShow:{seg:'filterSeg',attr:'f',label:{active:'Active',all:'Everyone',left:'Left clan'},def:'active'},
      mSort:{seg:'sortSeg',attr:'s',label:{th:'TH Level',participation:'Participation',missed:'Most Missed',delta:'TH Δ','name':'A–Z'},def:'th'},
      mView:{seg:'viewSeg',attr:'v',label:{stars:'Stars',delta:'TH Δ',full:'Detail'},def:'stars'},
      mWin:{seg:'windowSeg',attr:'w',label:{'7':'7d','30':'30d','60':'60d','90':'90d','all':'All','custom':'Custom…'},def:'60'},
    };
    function setLabel(btnId,val){
      const btn=document.getElementById(btnId);
      if(!btn)return;
      const c=cfg[btnId];
      const valEl=btn.querySelector('.mctl-val');
      if(valEl&&c)valEl.textContent=c.label[val]||val;
    }
    function openDrop(triggerBtn,btnId){
      if(!drop)return;
      const c=cfg[btnId];if(!c)return;
      // Build options
      const seg=document.getElementById(c.seg);
      if(!seg)return;
      const cur=seg.querySelector('[aria-pressed="true"]');
      const curVal=cur?cur.dataset[c.attr]:'';
      drop.innerHTML=Object.entries(c.label).map(([v,l])=>{
        const on=v===curVal?' md-on':'';
        return'<button class="'+on+'" data-val="'+v+'">'+l+'</button>';
      }).join('');
      // Position below button
      const r=triggerBtn.getBoundingClientRect();
      const dw=160;
      let left=r.left;
      if(left+dw>window.innerWidth-8)left=window.innerWidth-8-dw;
      drop.style.top=(r.bottom+6)+'px';
      drop.style.left=Math.max(8,left)+'px';
      drop.classList.add('open');
      activeBtn=btnId;
      // Click handler
      drop.onclick=e=>{
        const b=e.target.closest('[data-val]');if(!b)return;
        const v=b.dataset.val;
        const target=seg.querySelector('[data-'+c.attr+'="'+v+'"]');
        if(target)target.click();
        setLabel(btnId,v);
        drop.classList.remove('open');
        activeBtn=null;
        // Special: if custom window, show date range for mobile
        if(btnId==='mWin'&&v==='custom'){
          const cr=document.getElementById('customRange');
          if(cr)cr.classList.add('visible');
        }
      };
    }
    Object.keys(cfg).forEach(id=>{
      const btn=document.getElementById(id);
      if(!btn)return;
      btn.addEventListener('click',e=>{
        e.stopPropagation();
        if(drop.classList.contains('open')&&activeBtn===id){drop.classList.remove('open');activeBtn=null;return;}
        openDrop(btn,id);
      });
    });
    // Legend
    const mLeg=document.getElementById('mLeg');
    if(mLeg&&sheet){
      mLeg.addEventListener('click',e=>{e.stopPropagation();sheet.classList.add('open');});
    }
    if(legClose)legClose.addEventListener('click',()=>sheet.classList.remove('open'));
    document.addEventListener('click',()=>{drop.classList.remove('open');activeBtn=null;});
    document.addEventListener('keydown',e=>{
      if(e.key==='Escape'){drop.classList.remove('open');sheet.classList.remove('open');}
    });
  })();
})();
</script>
</body>
</html>"""

html = _HTML.replace('__WARDATA_JSON__', _wardata_json)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'index.html')
with open(out, 'w', encoding='utf-8') as f:
    f.write(html)
print(f"Written: {out}")

# ── CWL Page Generation ───────────────────────────────────────────────────────
_MONTHS_CWL = ['','Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']

def _cwl_sid(y, m):   return f"s{y}{m:02d}"
def _cwl_slbl(y, m):  return f"{_MONTHS_CWL[m]} {y}"

def _cwl_is_prep(war):
    """A CWL round in prep: in_prog=True but zero attacks from anyone."""
    return war['in_prog'] and sum(pd.get('a', 0) for pd in war['players'].values()) == 0

# ── CWL bonus history (MANUAL DATA — update_tracker.py never touches this) ──
# Player display-name -> list of "Mon YY" / "Mon YY (N)" award dates (N = CWL # within a month).
BONUS_HISTORY = {
    "stage6yo": ["Aug 26"],
    "tiger king": ["Aug 26"],
    "Mason": ["Aug 26"],
    "kk": ["Aug 26"],
    "roham": ["Jul 26"],
    "Slime": ["Jul 26"],
    "@INSTAGRAM": ["Jun 26 (2)", "Aug 26"],
    "Tomahawk": ["Jun 26 (2)"],
    "SubZero": ["Jun 26 (2)"],
    "SWAGMUFFIN90": ["Jun 26 (2)"],
    "Brodie": ["Jun 26 (2)"],
    "Jac": ["Jun 26 (2)"],
    "Gr8Conqueror": ["Jun 26 (2)"],
    "Americanpatriot": ["Feb 26", "May 26", "Jul 26"],
    "Dashinaw": ["Feb 26"],
    "EVAL01": ["Feb 26"],
    "Pharah": ["Feb 26", "May 26"],
    "Rampage": ["Feb 26"],
    "spectazen": ["Feb 26"],
    "Stevie Wonder": ["Feb 26"],
    "TyrantLeo": ["Feb 26"],
    "arius67'": ["Mar 26", "Jun 26 (1)", "Aug 26"],
    "Cole": ["Mar 26", "Jun 26 (1)"],
    "DandyPickle": ["Mar 26", "Jun 26 (2)"],
    "dexd": ["Mar 26"],
    "Gary": ["Mar 26"],
    "MR. ASURAN YT": ["Mar 26"],
    "studkiller": ["Mar 26", "Jun 26 (2)", "Aug 26"],
    "UNSTOPPABLE ADI": ["Mar 26", "Jun 26 (2)"],
    "Aye": ["Apr 26"],
    "BlurTrigr": ["Apr 26"],
    "Dragon": ["Apr 26"],
    "drybonez": ["Apr 26"],
    "high": ["Apr 26"],
    "krump": ["Apr 26"],
    "⚡️LSWreckless⚡️": ["Apr 26"],
    "MACK": ["Apr 26"],
    "MiniPekka": ["Apr 26", "Jul 26"],
    "Pam from HR": ["Apr 26"],
    "Party": ["Apr 26"],
    "Big Steppa": ["May 26", "Jul 26"],
    "Brandon": ["May 26"],
    "crimpo": ["May 26", "Jul 26"],
    "DE1": ["May 26"],
    "F16": ["May 26"],
    "Kizaru": ["May 26", "Jul 26"],
    "Loading…": ["May 26"],
    "Marrow": ["May 26", "Jul 26"],
    "uhlisuh": ["May 26"],
    "gen": ["Jun 26 (1)", "Aug 26"],
    "Ste": ["Jun 26 (1)", "Aug 26"],
    "jj": ["Jun 26 (1)"],
    "Halid #1": ["Jun 26 (1)"],
    "SwiftyKinja": ["Jun 26 (1)", "Aug 26"],
    "rinz": ["Jun 26 (1)"],
    "SurgeGold": ["Jun 26 (1)", "Aug 26"],
    "Sumairu": ["Jun 26 (1)"],
}
def _bonus_val(dates):
    """Sort value from 'Mon YY' / 'Mon YY (N)': older=lower; later CWL within a month ranks higher; 0 if never."""
    _MON = {"jan":1,"feb":2,"mar":3,"apr":4,"may":5,"jun":6,"jul":7,"aug":8,"sep":9,"oct":10,"nov":11,"dec":12}
    best = 0
    for _d in dates:
        try:
            _p = _d.split()
            _v = ((2000 + int(_p[1])) * 12 + _MON[_p[0][:3].lower()]) * 10 + (int(_p[2].strip("()")) if len(_p) > 2 else 0)
            if _v > best: best = _v
        except Exception:
            pass
    return best

# Group CWL wars into distinct seasons. Normally one CWL per calendar month, but
# CoC occasionally runs two in a month - split them by date gap (>4 days = new CWL).
_cwl_all = sorted([_w for _w in wars if _w['cwl']], key=lambda w: _parse_war_date(w['date']))
_cwl_clusters = []
for _cw in _cwl_all:
    _cdt = _parse_war_date(_cw['date'])
    if _cwl_clusters and (_cdt - _parse_war_date(_cwl_clusters[-1][-1]['date'])).days <= 4:
        _cwl_clusters[-1].append(_cw)
    else:
        _cwl_clusters.append([_cw])
# Label each cluster; add " (1)/(2)" only when one calendar month has multiple CWLs
_cwl_month_total = {}
for _cl in _cwl_clusters:
    _d0 = _parse_war_date(_cl[0]['date'])
    _cwl_month_total[(_d0.year, _d0.month)] = _cwl_month_total.get((_d0.year, _d0.month), 0) + 1
_cwl_month_occ = {}
_cwl_groups = []
for _cl in _cwl_clusters:
    _d0 = _parse_war_date(_cl[0]['date'])
    _gy, _gm = _d0.year, _d0.month
    if _cwl_month_total[(_gy, _gm)] > 1:
        _cwl_month_occ[(_gy, _gm)] = _cwl_month_occ.get((_gy, _gm), 0) + 1
        _occ = _cwl_month_occ[(_gy, _gm)]
        _gsid = _cwl_sid(_gy, _gm) + "_" + str(_occ)
        _gslbl = _cwl_slbl(_gy, _gm) + " (" + str(_occ) + ")"
    else:
        _gsid = _cwl_sid(_gy, _gm)
        _gslbl = _cwl_slbl(_gy, _gm)
    _cwl_groups.append({'rounds': _cl, 'cy': _gy, 'cm': _gm, 'sid': _gsid, 'slbl': _gslbl})
_cwl_groups.sort(key=lambda g: _parse_war_date(g['rounds'][-1]['date']), reverse=True)

_cwl_seasons_out = []
for _grp in _cwl_groups:
    cy, cm = _grp['cy'], _grp['cm']
    _crounds = _grp['rounds']

    # Per-player stats — only non-prep rounds count toward stats
    _cspl = {}        # canonical key -> stats
    _nr_all = len(_crounds)  # total rounds including prep (for rd[] array size)

    # Pass 1: register every player seen in ANY round (for full roster)
    for _crw in _crounds:
        for _cpkey, _cpd in _crw['players'].items():
            _cpname = _cpd.get('name', _cpkey) if _cpkey.startswith('#') else _cpkey
            _ccanon = _cpkey if _cpkey.startswith('#') else _name_to_tag.get(_cpkey, _cpkey)
            if _ccanon not in _cspl:
                _cm = _members.get(_ccanon, {})
                _cth = _cpd.get('th', 0) or _cm.get('th', 0)
                _cspl[_ccanon] = {
                    'name': _cpname, 'th': _cth,
                    'active': _cm.get('status', 'left') == 'active',
                    's3':0,'s2':0,'s1':0,'s0':0,'ri':0,'rp':0,'ms':0,'st':0,
                    'in_cwl': True,
                    'rd': [None] * _nr_all  # per-round slot indexed same as _crounds
                }

    # Pass 2: fill stats + per-round detail for ALL rounds (prep rounds shown but not counted in stats)
    _non_prep_nr = 0  # count non-prep rounds for season KPIs
    for _ri, _crw in enumerate(_crounds):
        _is_prep = _cwl_is_prep(_crw)
        if not _is_prep:
            _non_prep_nr += 1
        for _cpkey, _cpd in _crw['players'].items():
            _ccanon = _cpkey if _cpkey.startswith('#') else _name_to_tag.get(_cpkey, _cpkey)
            if _ccanon not in _cspl:
                continue
            _cp = _cspl[_ccanon]

            if _is_prep:
                # Prep round: show as PREP in the column, don't count toward stats
                _cp['rd'][_ri] = {'prep': True}
                continue

            _cused = _cpd.get('a', 0)
            _cstars = _cpd.get('s', 0)

            # Store per-round detail: a=attacks_used, st=stars, live=is_round_live, d=TH-delta/attack
            _cth_atk = _cpd.get('th', 0)
            _crd_d = [(_cak[3] - _cth_atk) for _cak in _cpd.get('atks', []) if _cak[3] and _cth_atk]
            _cp['rd'][_ri] = {'a': _cused, 'st': _cstars, 'live': _crw['in_prog'], 'd': _crd_d}

            _cp['ri'] += 1
            if _cused > 0:
                _cp['rp'] += 1
                _cp['st'] += _cstars
                _catks = _cpd.get('atks', [])
                if _catks:
                    for _cak in _catks:
                        _cas = _cak[1]
                        if _cas == 3:   _cp['s3'] += 1
                        elif _cas == 2: _cp['s2'] += 1
                        elif _cas == 1: _cp['s1'] += 1
                        else:           _cp['s0'] += 1
                else:
                    if _cstars == 3:   _cp['s3'] += 1
                    elif _cstars == 2: _cp['s2'] += 1
                    elif _cstars == 1: _cp['s1'] += 1
                    else:              _cp['s0'] += 1
            elif not _crw['in_prog']:
                _cp['ms'] += 1  # missed: completed round, 0 attacks

    # Add all currently ACTIVE members not in any CWL round this season
    for _ckey, _cm3 in _members.items():
        if _cm3.get('status') != 'active':
            continue
        if _ckey in _cspl:
            continue
        _cm3name = _cm3.get('name', _ckey)
        if any(_p.get('name') == _cm3name for _p in _cspl.values()):
            continue
        _cth3 = _cm3.get('th', 0) or PLAYER_TH.get(_cm3name, 0)
        _cspl[_ckey] = {
            'name': _cm3name, 'th': _cth3, 'active': True,
            's3':0,'s2':0,'s1':0,'s0':0,'ri':0,'rp':0,'ms':0,'st':0,
            'in_cwl': False,
            'rd': [None] * _nr_all
        }

    # Build sorted player list
    _cplayer_list = []
    for _ccanon, _cp in _cspl.items():
        _cms = _cp.get('ms', 0)
        _cav = round(_cp['st'] / _cp['rp'], 2) if _cp['rp'] > 0 else 0
        _cin_cwl = _cp.get('in_cwl', True)
        if not _cin_cwl:        _crwv = 'notcwl'
        elif _cp['st'] >= 8:    _crwv = 'full'
        elif _cp['st'] > 0:     _crwv = 'short'
        else:                   _crwv = 'none'
        _cplayer_list.append({
            'name': _cp['name'], 'th': _cp['th'], 'active': _cp['active'],
            'ri': _cp['ri'], 'rp': _cp['rp'], 'ms': _cms, 'st': _cp['st'],
            's3': _cp['s3'], 's2': _cp['s2'], 's1': _cp['s1'], 's0': _cp['s0'],
            'av': _cav, 'rw': _crwv, 'in_cwl': _cin_cwl,
            'rd': _cp.get('rd', [None] * _nr_all),
            'bn': BONUS_HISTORY.get(_cp['name'], []),
            'bnv': _bonus_val(BONUS_HISTORY.get(_cp['name'], []))
        })
    _cplayer_list.sort(key=lambda p: (0 if p['in_cwl'] else 1, -p['st'], -p['rp'], p['name'].lower()))

    # Round strip data (distinguish PREP from LIVE)
    _cround_strips = []
    for _crw in _crounds:
        _is_prep_round = _cwl_is_prep(_crw)
        if _is_prep_round:
            _crres = 'prep'
        else:
            _crc = RESULTS.get(_crw['id'], '')
            if _crw['in_prog']:    _crres = 'live'
            elif _crc == 'W':      _crres = 'win'
            elif _crc == 'L':      _crres = 'loss'
            elif _crc == 'D':      _crres = 'draw'
            else:                  _crres = 'draw'
        _crstar = sum(_cpd.get('s', 0) for _cpd in _crw['players'].values())
        _cdp = _crw['date'].split('/')
        _cdd = f"{_cdp[0]}/{_cdp[1]}" if len(_cdp) >= 2 else _crw['date']
        _cround_strips.append({'opp': _crw['opp'], 'result': _crres, 'stars': _crstar, 'date': _cdd})

    # Season KPIs — exclude "not in CWL" players and prep rounds
    _cwl_in = [p for p in _cplayer_list if p['in_cwl']]
    _ctot = sum(p['st'] for p in _cwl_in)
    _cfull = sum(1 for p in _cwl_in if p['rw'] == 'full')
    _ctot_atks = sum(p['s3']+p['s2']+p['s1']+p['s0'] for p in _cwl_in)
    _ctot_3star = sum(p['s3'] for p in _cwl_in)
    _c3pct = round(_ctot_3star / _ctot_atks * 100) if _ctot_atks else 0
    _ctot_rp = sum(p['rp'] for p in _cwl_in)
    _cavg = round(_ctot / _ctot_rp, 2) if _ctot_rp else 0
    _cn_cwl = len(_cwl_in)
    _cwins   = sum(1 for r in _cround_strips if r['result'] == 'win')
    _closses = sum(1 for r in _cround_strips if r['result'] == 'loss')
    _cdraws  = sum(1 for r in _cround_strips if r['result'] == 'draw')
    _crec = f"W{_cwins} · L{_closses}" + (f" · D{_cdraws}" if _cdraws else "")

    _cwl_seasons_out.append({
        'id': _grp['sid'],
        'label': _grp['slbl'],
        'nr': _non_prep_nr,
        'np': _cn_cwl,
        'rounds': _cround_strips,
        'players': _cplayer_list,
        'kpis': {
            'tot': _ctot, 'full': _cfull, 'np': _cn_cwl,
            '3pct': _c3pct, 'avg': _cavg, 'record': _crec,
            'wins': _cwins, 'bonus': 10 * _cwins, 'official': _ctot + 10 * _cwins
        }
    })

import json as _json
_cwl_data_json = _json.dumps({'seasons': _cwl_seasons_out}, ensure_ascii=False, separators=(',',':'))

_CWL_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Buzzzzz &#8212; CWL Tracker</title>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&family=Oswald:wght@400;500;600;700&display=swap" rel="stylesheet"/>
<style>
:root{
  --bg:#0a0d0a;--surface:#11150f;--surface2:#0d110c;--surface3:#161c14;
  --ink:#e8eee2;--muted:#8a9484;--faint:#5d655a;
  --line:#222a20;--line2:#2d362a;
  --star:#e3a92b;--accent:#e3a92b;
  --full-bg:oklch(0.345 0.085 152);--full-tx:oklch(0.88 0.13 150);--full-bd:oklch(0.45 0.09 152);
  --part-bg:oklch(0.40 0.085 82);--part-tx:oklch(0.90 0.12 88);--part-bd:oklch(0.50 0.09 82);
  --miss-bg:oklch(0.40 0.145 28);--miss-tx:oklch(0.88 0.12 30);--miss-bd:oklch(0.52 0.16 28);
  --none-bg:#0e120d;--none-tx:#39402f;
  --live-bg:oklch(0.40 0.09 244);--live-tx:oklch(0.88 0.1 244);--live-bd:oklch(0.5 0.1 244);
  --hf:'Oswald',sans-serif;--bf:'JetBrains Mono',monospace;
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;overflow:hidden}
body{background:var(--bg);color:var(--ink);font-family:var(--bf);-webkit-font-smoothing:antialiased;
     display:flex;flex-direction:column}
a{text-decoration:none}

/* Header — full width, same as main tracker */
header{flex:0 0 auto;display:flex;align-items:center;gap:14px;padding:13px 20px;border-bottom:1px solid var(--line);
       background:linear-gradient(180deg,var(--surface3),var(--surface));flex-wrap:wrap}
.back-link{font-family:var(--hf);font-size:12.5px;font-weight:600;color:var(--muted);border:1px solid var(--line2);
           padding:5px 11px;border-radius:6px;letter-spacing:.05em;transition:color .15s,border-color .15s;white-space:nowrap}
.back-link:hover{color:var(--ink);border-color:var(--muted)}
.hbrand{flex:1;display:flex;align-items:center;gap:10px}
.crest{width:34px;height:34px;border-radius:5px;display:grid;place-items:center;font-family:var(--hf);
       font-size:18px;font-weight:700;background:transparent;border:1px solid var(--star);color:var(--star);
       clip-path:polygon(0 0,100% 0,100% 76%,76% 100%,0 100%)}
h1{font-family:var(--hf);font-size:19px;font-weight:600;letter-spacing:1px;text-transform:uppercase;line-height:1}
.hsub{font-size:12px;color:var(--muted);margin-top:3px}
select.season-sel{background:var(--surface2);border:1px solid var(--line2);color:var(--ink);
                  font-family:var(--hf);font-size:13px;font-weight:600;
                  padding:6px 36px 6px 13px;border-radius:7px;cursor:pointer;letter-spacing:.04em;
                  outline:none;appearance:none;-webkit-appearance:none;
                  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='10' height='6' viewBox='0 0 10 6'%3E%3Cpath d='M0 0l5 6 5-6z' fill='%23e3a92b'/%3E%3C/svg%3E");
                  background-repeat:no-repeat;background-position:right 12px center}
select.season-sel:focus{border-color:var(--star)}

/* Scrollable body content — capped width so it's readable on big monitors */
.page-body{flex:1;overflow:auto;min-height:0;display:flex;flex-direction:column;align-items:flex-start}
.content{width:100%;max-width:1500px}

/* Round strip */
.rounds-wrap{padding:12px 20px;border-bottom:1px solid var(--line);background:var(--surface2);overflow-x:auto}
.rounds{display:flex;gap:8px;min-width:max-content}
.rchip{background:var(--surface);border:1px solid var(--line2);border-radius:9px;padding:9px 10px;
       width:138px;min-width:138px;max-width:138px;text-align:center;overflow:hidden}
.rchip.win{border-color:var(--full-bd);background:oklch(0.11 0.025 152)}
.rchip.loss{border-color:var(--miss-bd);background:oklch(0.13 0.04 28)}
.rchip.live{border-color:var(--live-bd);background:oklch(0.13 0.03 244)}
.rchip.prep{border-color:var(--line2);background:var(--surface2);opacity:.6}
.rnum{font-family:var(--hf);font-size:10px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--faint);margin-bottom:4px}
.rres{display:inline-block;font-family:var(--hf);font-size:13px;font-weight:700;padding:1px 8px;
      border-radius:4px;letter-spacing:.05em;margin-bottom:5px}
.rres.win{color:var(--full-tx);background:var(--full-bg)}
.rres.loss{color:var(--miss-tx);background:var(--miss-bg)}
.rres.draw{color:var(--muted);background:var(--surface3)}
.rres.live{color:var(--live-tx);background:var(--live-bg)}
.rres.prep{color:var(--faint);background:var(--surface3);font-size:11px}
.ropp{font-size:10.5px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:115px;margin:0 auto}
.rstars{font-size:11.5px;color:var(--star);margin-top:4px;font-family:var(--hf);font-weight:600}

/* KPI strip */
.kpi-strip{display:flex;border-bottom:1px solid var(--line);overflow-x:auto;background:var(--surface)}
.kpi{padding:11px 22px;border-right:1px solid var(--line);display:flex;flex-direction:column;gap:3px;min-width:130px}
.kpi .k{font-size:10.5px;letter-spacing:.05em;text-transform:uppercase;color:var(--muted);font-weight:600}
.kpi .v{font-family:var(--hf);font-size:26px;font-weight:600;line-height:1;letter-spacing:-.5px}
.kpi .u{font-size:11px;color:var(--faint)}

/* Table */
.tbl-wrap{overflow-x:auto}
table{border-collapse:collapse;width:100%}
thead th{background:var(--surface2);padding:8px 10px;text-align:left;font-size:10.5px;text-transform:uppercase;
         letter-spacing:.05em;color:var(--muted);border-bottom:2px solid var(--line);border-right:1px solid var(--line2);
         white-space:nowrap;cursor:pointer;user-select:none;font-family:var(--bf);font-weight:600;position:sticky;top:0;z-index:2}
thead th:last-child{border-right:none}
thead th:hover{color:var(--star)}
thead th.sorted{color:var(--star)}
thead th.nosort{cursor:default}
thead th.nosort:hover{color:var(--muted)}
.sort-arrow{font-size:9px;opacity:.8;margin-left:3px}
tbody tr{transition:background .1s}
tbody tr:hover td{filter:brightness(1.12)}
tbody tr.row-full{background:oklch(0.10 0.022 152)}
td{padding:8px 10px;vertical-align:middle;border-right:1px solid var(--line2);border-bottom:1px solid var(--line)}
td:last-child{border-right:none}
.td-num{color:var(--faint);font-size:11px;text-align:center;width:30px;min-width:30px}
.td-c{text-align:center}

/* Round header */
th.rc-head{text-align:center;width:64px;min-width:64px;max-width:64px;padding:6px 4px;overflow:hidden}
.rh-num{font-family:var(--hf);font-size:12px;font-weight:700;color:var(--star)}
.rh-date{font-size:9px;color:var(--faint);margin-top:1px}
.rh-res{display:inline-block;font-family:var(--hf);font-size:9px;font-weight:700;padding:1px 5px;border-radius:3px;margin-top:2px;letter-spacing:.04em}
.rh-res.win{color:var(--full-tx);background:var(--full-bg)}
.rh-res.loss{color:var(--miss-tx);background:var(--miss-bg)}
.rh-res.draw{color:var(--muted);background:var(--surface3)}
.rh-res.live{color:var(--live-tx);background:var(--live-bg)}

/* Round cells */
td.rc{width:64px;min-width:64px;max-width:64px;height:44px;text-align:center;padding:2px;vertical-align:middle}
td.rc-none{background:var(--none-bg)}
td.rc-pend{background:oklch(0.22 0.06 244)}
td.rc-prep{background:var(--surface2)}
th.rc-head-prep{opacity:.55}
td.rc-miss{background:var(--miss-bg)}
td.rc-3{background:var(--full-bg)}
td.rc-2{background:oklch(0.34 0.09 88)}
td.rc-1{background:oklch(0.36 0.1 50)}
td.rc-0{background:oklch(0.30 0.09 28)}
.rc-val{font-family:var(--hf);font-size:16px;font-weight:700;line-height:1}
.rc-3 .rc-val{color:var(--full-tx)}
.rc-2 .rc-val{color:var(--part-tx)}
.rc-1 .rc-val{color:oklch(0.88 0.14 50)}
.rc-0 .rc-val{color:var(--miss-tx)}
.rc-pend .rc-val{color:var(--live-tx);font-size:11px;letter-spacing:.05em}
.rc-miss .rc-val{color:var(--miss-tx);font-size:13px}
.rc-prep .rc-val{color:var(--faint);font-size:10px;letter-spacing:.05em}

/* Player cell */
.pname{font-family:'Oswald';font-weight:500;font-size:14.5px;letter-spacing:.3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pmeta{display:flex;align-items:center;gap:4px;margin-top:2px;flex-wrap:wrap}
.badge{font-size:9px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;padding:1px 5px;border-radius:4px}
.badge.active{color:var(--full-tx);background:var(--full-bg)}
.badge.left{color:var(--miss-tx);background:var(--miss-bg)}
.thbadge{font-size:9px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;padding:1px 5px;border-radius:4px;
         color:oklch(0.88 0.12 244);background:oklch(0.32 0.07 244)}

/* Stars */
.stval{font-family:var(--hf);font-size:20px;font-weight:700;line-height:1;letter-spacing:-.3px}
.st-hi{color:var(--full-tx)}.st-mid{color:var(--star)}.st-lo{color:var(--part-tx)}.st-none{color:var(--faint)}

/* Breakdown */
.bkd{font-size:11px;color:var(--faint);font-variant-numeric:tabular-nums}
.b3{color:var(--full-tx)}.b2{color:var(--star)}.b1{color:var(--part-tx)}

/* Missed */
.ms0{color:var(--faint)}.ms1{color:oklch(0.92 0.16 88)}.ms2{color:oklch(0.90 0.18 48)}.ms3{color:var(--miss-tx)}

/* Avg */
.av-hi{color:var(--full-tx)}.av-mid{color:var(--star)}.av-lo{color:var(--part-tx)}.av-bad{color:var(--miss-tx)}

.dch{font-family:'JetBrains Mono',monospace;font-size:9px;font-weight:700;padding:0 3px;border-radius:4px;line-height:1.5;letter-spacing:-.02em;display:inline-block}
.dch.up{color:oklch(0.86 0.12 244);background:oklch(0.40 0.09 244)}
.dch.dip{color:oklch(0.88 0.13 56);background:oklch(0.43 0.11 56)}
.dch.even{color:var(--muted);background:var(--surface3)}
.rc-d{margin-top:2px;text-align:center;line-height:1}
.bwrap{display:inline-flex;gap:3px;align-items:center}
.bchip{background:var(--full-bg);border:1px solid var(--full-bd);color:var(--full-tx);border-radius:4px;padding:1px 5px;font-size:10.5px;font-weight:500;white-space:nowrap;font-family:'JetBrains Mono',monospace}
/* Reward chips */
.rew{display:inline-block;border-radius:6px;padding:2px 9px;font-size:11px;font-weight:700;white-space:nowrap;border:1px solid}
.rew.full{color:var(--full-tx);background:var(--full-bg);border-color:var(--full-bd)}
.rew.short{color:var(--part-tx);background:var(--part-bg);border-color:var(--part-bd)}
.rew.none{color:var(--miss-tx);background:var(--miss-bg);border-color:var(--miss-bd)}
.rew.notcwl{color:var(--faint);background:var(--surface3);border-color:var(--line2)}
</style>
</head>
<body>

<header>
  <a href="index.html" class="back-link">&#8592; War Tracker</a>
  <div class="hbrand">
    <div class="crest">B</div>
    <div>
      <h1>CWL Tracker</h1>
      <div class="hsub">Buzzzzz &middot; #2GGL80JL0</div>
    </div>
  </div>
  <select class="season-sel" id="seasonSel" onchange="switchSeason(this.value)"></select>
</header>

<div class="page-body">
<div class="content">
  <div class="rounds-wrap"><div class="rounds" id="rounds"></div></div>
  <div class="kpi-strip" id="kpis"></div>
  <div class="tbl-wrap">
  <table>
    <thead id="cwl-thead"></thead>
    <tbody id="tbody"></tbody>
  </table>
  </div>
</div>
</div>

<script>
(function(){
const D=__CWL_DATA_JSON__;
let curSid=D.seasons[0].id, curSort='st';

function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
function stripEmoji(s){return s.replace(/[^\\x20-\\x7E\\xC0-\\u024F]+/g,'').trim();}

// Populate dropdown
const sel=document.getElementById('seasonSel');
D.seasons.forEach(s=>{
  const o=document.createElement('option');
  o.value=s.id; o.textContent=s.label;
  if(s.id===curSid)o.selected=true;
  sel.appendChild(o);
});

function switchSeason(sid){curSid=sid;render();}
window.switchSeason=switchSeason;

// Column header click sorting
document.getElementById('cwl-thead').addEventListener('click',e=>{
  const th=e.target.closest('th[data-sort]');
  if(!th)return;
  curSort=th.dataset.sort;
  renderTable(getSeason());
});

function getSeason(){return D.seasons.find(s=>s.id===curSid);}

const RMAP={win:'W',loss:'L',draw:'D',live:'LIVE',prep:'PREP'};
function renderRounds(season){
  const RLAB=['R1','R2','R3','R4','R5','R6','R7'];
  document.getElementById('rounds').innerHTML=season.rounds.map((r,i)=>{
    const isPrep=r.result==='prep';
    return '<div class="rchip '+r.result+'">'+
      '<div class="rnum">'+(RLAB[i]||('R'+(i+1)))+' &middot; '+r.date+'</div>'+
      '<div><span class="rres '+r.result+'">'+(RMAP[r.result]||'?')+'</span></div>'+
      '<div class="ropp" title="'+esc(r.opp)+'">'+esc(r.opp)+'</div>'+
      (isPrep?'<div class="rstars" style="opacity:.4">—</div>':
               '<div class="rstars">&#9733; '+r.stars+'</div>')+
      '</div>';
  }).join('');
}

function renderKpis(season){
  const k=season.kpis;
  const nr=season.rounds.filter(r=>r.result!=='prep').length;
  const items=[
    {k:'Record',          v:k.record,             u:nr+' rounds played',   c:'var(--full-tx)'},
    {k:'Total &#9733;',   v:k.tot,                u:k.bonus?('+'+k.bonus+' win bonus &#8594; '+k.official+' official'):'clan stars',           c:'var(--star)'},
    {k:'Full Reward',     v:k.full,               u:'&#8805;8&#9733; earned',c:'var(--full-tx)'},
    {k:'3&#9733; Rate',   v:k['3pct']+'%',        u:'of all attacks',       c:'var(--full-tx)'},
    {k:'Avg &#9733;/War', v:k.avg.toFixed(2),     u:'per round played',     c:'var(--star)'},
  ];
  document.getElementById('kpis').innerHTML=items.map(it=>
    '<div class="kpi"><div class="k">'+it.k+'</div>'+
    '<div class="v" style="color:'+it.c+'">'+it.v+'</div>'+
    '<div class="u">'+it.u+'</div></div>'
  ).join('');
}

const RW_ORDER={full:0,short:1,none:2,notcwl:3};
function rdSortKey(p,ri){
  const rd=(p.rd||[])[ri];
  if(!rd||rd.prep)return{tier:3,st:0};  // not rostered / prep → bottom
  if(rd.a>0)return{tier:0,st:rd.st};   // attacked → sort by stars desc
  if(rd.live)return{tier:1,st:0};      // pending (live, no attack yet)
  return{tier:2,st:0};                 // missed
}
function sortPlayers(players){
  // "not in CWL" always floats to the bottom
  const inCwl=players.filter(p=>p.in_cwl);
  const notCwl=players.filter(p=>!p.in_cwl).sort((a,b)=>a.name.localeCompare(b.name));
  if(curSort==='st')      inCwl.sort((a,b)=>b.st-a.st||b.rp-a.rp||a.name.localeCompare(b.name));
  else if(curSort==='rp') inCwl.sort((a,b)=>b.ri-a.ri||b.rp-a.rp||b.st-a.st||a.name.localeCompare(b.name));
  else if(curSort==='av') inCwl.sort((a,b)=>b.av-a.av||b.st-a.st||a.name.localeCompare(b.name));
  else if(curSort==='ms') inCwl.sort((a,b)=>b.ms-a.ms||a.name.localeCompare(b.name));
  else if(curSort==='rw') inCwl.sort((a,b)=>RW_ORDER[a.rw]-RW_ORDER[b.rw]||b.st-a.st||a.name.localeCompare(b.name));
  else if(curSort==='bn') inCwl.sort((a,b)=>(a.bnv||0)-(b.bnv||0)||(b.av||0)-(a.av||0)||(b.st||0)-(a.st||0)||a.name.localeCompare(b.name));
  else if(curSort==='th') inCwl.sort((a,b)=>(b.th||0)-(a.th||0)||a.name.localeCompare(b.name));
  else if(/^r\d+$/.test(curSort)){
    const ri=parseInt(curSort.slice(1),10);
    inCwl.sort((a,b)=>{
      const ka=rdSortKey(a,ri),kb=rdSortKey(b,ri);
      return ka.tier-kb.tier||kb.st-ka.st||a.name.localeCompare(b.name);
    });
  }
  else inCwl.sort((a,b)=>a.name.localeCompare(b.name));
  return [...inCwl,...notCwl];
}

function stCls(st){return st>=8?'st-hi':st>=5?'st-mid':st>=1?'st-lo':'st-none';}
function avCls(av){return av>=2.9?'av-hi':av>=2.5?'av-mid':av>=1.5?'av-lo':'av-bad';}
function msCls(ms){return ms===0?'ms0':ms===1?'ms1':ms===2?'ms2':'ms3';}
const REW_LABEL={full:'&#10003; Full',short:'&#9651; Short',none:'&#x2715; None',notcwl:'&mdash;'};

function dCls(d){return d>0?'up':(d<0?'dip':'even');}
function dArrow(d){return d>0?'▲':(d<0?'▼':'=');}
function dTxt(d){return d>0?'+'+d:(d<0?'−'+Math.abs(d):'0');}
function rcCell(rd){
  // rd = null (not in round) | {prep:true} | {a,st,live}
  if(!rd) return '<td class="rc rc-none"></td>';
  if(rd.prep) return '<td class="rc rc-prep"><div class="rc-val">PREP</div></td>';
  if(rd.a>0){
    const cls='rc-'+Math.min(rd.st,3);
    const dc=(rd.d||[]).map(function(d){return '<span class="dch '+dCls(d)+'">'+dArrow(d)+(d?dTxt(d):'')+'</span>';}).join('');
    return '<td class="rc '+cls+'"><div class="rc-val">'+rd.st+'&#9733;</div>'+(dc?'<div class="rc-d">'+dc+'</div>':'')+'</td>';
  }
  if(rd.live) return '<td class="rc rc-pend"><div class="rc-val">PEND</div></td>';
  return '<td class="rc rc-miss"><div class="rc-val">&#x2715;</div></td>';
}

function bonusCell(p){
  const b=p.bn||[];
  if(!b.length)return '<span class="bkd">&mdash;</span>';
  return '<span class="bwrap">'+b.map(function(d){return '<span class="bchip">'+d+'</span>';}).join('')+'</span>';
}
function renderTable(season){
  const players=sortPlayers(season.players);
  // Include ALL rounds (prep rounds show as dim PREP columns)
  const allRounds=season.rounds;

  // Build thead dynamically
  const RMAP2={win:'W',loss:'L',draw:'D',live:'LIVE',prep:'PREP'};
  const rCols=allRounds.map((r,i)=>
    '<th data-sort="r'+i+'" class="rc-head'+(r.result==='prep'?' rc-head-prep':'')+'">'+
      '<div class="rh-num">R'+(i+1)+'</div>'+
      '<div class="rh-date">'+r.date+'</div>'+
      '<div><span class="rh-res '+r.result+'">'+(RMAP2[r.result]||'?')+'</span></div>'+
    '</th>'
  ).join('');
  const statCols=
    '<th class="nosort td-num">#</th>'+
    '<th data-sort="th" style="min-width:185px">Player</th>'+
    rCols+
    '<th data-sort="st" class="td-c">Stars</th>'+
    '<th class="nosort td-c" style="min-width:110px">3&#9733;&middot;2&#9733;&middot;1&#9733;&middot;0&#9733;</th>'+
    '<th data-sort="ms" class="td-c">Missed</th>'+
    '<th data-sort="av" class="td-c">Avg &#9733;</th>'+
    '<th data-sort="rw" class="td-c">8&#9733; Reward</th>'+
    '<th data-sort="bn" class="td-c" style="min-width:96px" title="Sort: never-received and longest-since-bonus first (oldest to newest); same month ordered by Avg">Bonus</th>';
  document.getElementById('cwl-thead').innerHTML='<tr>'+statCols+'</tr>';
  // Apply sort indicator once, cleanly — no accumulation possible
  document.querySelectorAll('#cwl-thead th[data-sort]').forEach(function(th){
    if(th.dataset.sort===curSort){
      th.classList.add('sorted');
      var sp=document.createElement('span');
      sp.className='sort-arrow'; sp.textContent='▼';
      th.appendChild(sp);
    }
  });

  document.getElementById('tbody').innerHTML=players.map((p,i)=>{
    const notCwl=!p.in_cwl;
    const bk=notCwl?'<span class="bkd">&mdash;</span>':
              '<span class="b3">'+p.s3+'</span><span class="bkd">&middot;</span>'+
              '<span class="b2">'+p.s2+'</span><span class="bkd">&middot;</span>'+
              '<span class="b1">'+p.s1+'</span><span class="bkd">&middot;'+p.s0+'</span>';
    const rdCells=allRounds.map((_,ri)=>rcCell((p.rd||[])[ri])).join('');
    const row_cls=p.rw==='full'?'row-full':'';
    return '<tr class="'+row_cls+'">'+
      '<td class="td-num">'+(i+1)+'</td>'+
      '<td>'+
        '<div class="pname" title="'+esc(p.name)+'">'+esc(stripEmoji(p.name))+'</div>'+
        '<div class="pmeta">'+
          '<span class="badge '+(p.active?'active':'left')+'">'+(p.active?'Active':'Left')+'</span>'+
          (p.th?'<span class="thbadge">TH'+p.th+'</span>':'')+
        '</div>'+
      '</td>'+
      rdCells+
      '<td class="td-c">'+(notCwl?'<span class="bkd">&mdash;</span>':'<span class="stval '+stCls(p.st)+'">'+p.st+'</span>')+'</td>'+
      '<td class="td-c">'+bk+'</td>'+
      '<td class="td-c">'+(notCwl?'<span class="bkd">&mdash;</span>':'<span class="'+msCls(p.ms)+'">'+p.ms+'</span>')+'</td>'+
      '<td class="td-c">'+(notCwl?'<span class="bkd">&mdash;</span>':'<span class="'+avCls(p.av)+'">'+(p.rp>0?p.av.toFixed(2):'&mdash;')+'</span>')+'</td>'+
      '<td class="td-c"><span class="rew '+p.rw+'">'+(REW_LABEL[p.rw]||'&mdash;')+'</span></td>'+
      '<td class="td-c">'+bonusCell(p)+'</td>'+
    '</tr>';
  }).join('');
}

function render(){
  const season=getSeason();
  if(!season)return;
  renderRounds(season);
  renderKpis(season);
  renderTable(season);
}

render();
})();
</script>
</body>
</html>"""

_cwl_html_out = _CWL_HTML.replace('__CWL_DATA_JSON__', _cwl_data_json)
_cwl_out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cwl.html')
with open(_cwl_out, 'w', encoding='utf-8') as f:
    f.write(_cwl_html_out)
print(f"Written: {_cwl_out}")
print(f"Size: {os.path.getsize(out):,} bytes")
