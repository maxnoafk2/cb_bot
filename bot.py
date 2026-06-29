{\rtf1\ansi\ansicpg1251\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww18420\viewh16900\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 import os\
import requests\
import re\
from telegram import Update\
from telegram.ext import Application, CommandHandler, ContextTypes\
\
TOKEN = os.getenv("TOKEN")\
\
\
def get_key_rate():\
    url = "https://www.cbr.ru/hd_base/KeyRate/"\
    r = requests.get(url, timeout=10)\
    html = r.text\
\
    matches = re.findall(r"(\\d\{2\}\\.\\d\{2\}\\.\\d\{4\}).*?(\\d+,\\d+)", html, re.DOTALL)\
\
    date, rate = matches[-1]\
    return float(rate.replace(",", ".")), date\
\
\
def calc(rate):\
    return \{\
        "\uc0\u1057 \u1086 \u1074 \u1082 \u1086 \u1084 \u1073 \u1072 \u1085 \u1082 ": round(rate * 0.69, 2),\
        "\uc0\u1058 \u1050 \u1041 ": round(rate - 4.5, 2),\
        "\uc0\u1040 \u1083 \u1100 \u1092 \u1072 -\u1041 \u1072 \u1085 \u1082 ": round(rate - 3.05, 2),\
        "\uc0\u1057 \u1080 \u1085 \u1072 \u1088 \u1072 ": round(rate - 1.9, 2),\
    \}\
\
\
def build(rate, date):\
    msg = f"\uc0\u55357 \u56522  \u1050 \u1083 \u1102 \u1095 \u1077 \u1074 \u1072 \u1103  \u1089 \u1090 \u1072 \u1074 \u1082 \u1072  \u1062 \u1041  \u1056 \u1060 \\n\u55357 \u56517  \{date\}\\n\u55357 \u56520  \{rate\}%\\n\\n"\
    for k, v in calc(rate).items():\
        msg += f"\{k\}: \{v\}%\\n"\
    return msg\
\
\
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):\
    await update.message.reply_text("\uc0\u55358 \u56598  \u1041 \u1086 \u1090  \u1088 \u1072 \u1073 \u1086 \u1090 \u1072 \u1077 \u1090 ! /rate")\
\
\
async def rate(update: Update, context: ContextTypes.DEFAULT_TYPE):\
    try:\
        rate, date = get_key_rate()\
        await update.message.reply_text(build(rate, date))\
    except Exception as e:\
        await update.message.reply_text(str(e))\
\
\
def main():\
    app = Application.builder().token(TOKEN).build()\
\
    app.add_handler(CommandHandler("start", start))\
    app.add_handler(CommandHandler("rate", rate))\
\
    print("Bot started")\
    app.run_polling()\
\
\
if __name__ == "__main__":\
    main()}