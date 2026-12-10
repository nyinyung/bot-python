import json
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
KNOWLEDGE_PATH = BASE_DIR / "knowledge.json"
TOKYAM_PATH = BASE_DIR / "ayamkrispy.json"

def get_reply(message):
    if message is None or not isinstance(message, str) or not message.strip():
        return "Halo! ada yang bisa saya bantu?"

    try:
        with open(TOKYAM_PATH , "r", encoding="utf-8") as file:
            knowledge = json.load(file)
    except FileNotFoundError:
        print(f"Error: File tidak ditemukan di {KNOWLEDGE_PATH}")
        return "Maaf, file data tidak ditemukan"
    except json.JSONDecodeError as e:
        print(f"JSON Rusak! lokasi: Baris {e.lineno}, Kolom {e.colno}")
        return "Maaf, sistem sedang mengalami gangguan."

    clean_words = re.findall(r'\w+', message.lower())
    clean_sentence = " ".join(clean_words)

    sorted_knowledge = sorted(knowledge.items(), key=lambda item: len(item[0]), reverse=True)

    replies = []
    remaining_sentence = clean_sentence

    for keyword, reply in sorted_knowledge:
        kw = keyword.lower()
        remaining_words = remaining_sentence.split()

        if " " not in kw:
            pola = rf"{re.escape(kw)}(nya|kah|lah|pun)?$"
            if any(re.match(pola, w) for w in remaining_words):
                replies.append(reply)
                remaining_sentence = re.sub(rf"\b{re.escape(kw)}(nya|kah|lah|pun)?\b", "", remaining_sentence)
        else:
            if kw in remaining_sentence:
                replies.append(reply)
                remaining_sentence = remaining_sentence.replace(kw, "")
        

    if replies:
        return "\n".join(replies)
    elif not message.strip():
        return "santai saja, kalau ada yang perlu dipertanyakan hubungi saya"

    return "mohon maaf, Saya tidak mengerti pesan anda"

if __name__ == "__main__":
    with open("user_message.json", "r", encoding="utf-8") as usr:
        loadusr = json.load(usr)

    for pesan in loadusr:
        print("user:", pesan)
        print("bot :", get_reply(pesan))
        print("-" * 30) 
