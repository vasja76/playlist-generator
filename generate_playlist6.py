# -*- coding: utf-8 -*-
import os
import re
from datetime import datetime
from zoneinfo import ZoneInfo

# === Настройки ===
INPUT_FILE = "playlist5.m3u8"   # Исходный плейлист
OUTPUT_FILE = "playlist6.m3u8"  # Фильтрованный плейлист

# === Список нужных каналов ===
CHANNELS = [
    "Первый канал",
    #"Россия 1",
    #"Рен ТВ",
    #"Звезда",
    #"СТС",
    "ТНТ",
    "Че",
    "Муз ТВ",
    #"Europa Plus",
    #"ТНТ Music",
    #"TV1000 Русское",
    #"Советское кино",
    #"Ю",
    #"Охота и Рыбалка",
    #"Animal Planet",
    #"Discovery",
    #"National Geographic",
    #"Наука 2.0",
    #"Вопросы и ответы",
    #"Nano TV",
    #"КВН ТВ",
    #"ТНТ4",
    #"Первый канал (+2)",
    #"Россия 1 (+2)",
    #"СТС (+2)",
    #"ТНТ (+2)",
    #"ТНТ4 (+2)",
    #"Че (+2)",
    #"Беларусь 1",
    #"Беларусь 24",
    #"К1",
    #"К2",
    #"Интер",
    #"Русская ночь",
    "EroLuxe Cinema",
    "EroLuxe Russian Teens",
    "xxx"
]

# === Проверка существования playlist5 ===
if not os.path.isfile(INPUT_FILE):
    print(f"Error: {INPUT_FILE} не найден. Сначала сформируйте playlist5.")
    exit(1)
    
# === Формируем дату для первой строки плейлиста ===
playlist_date = datetime.now(ZoneInfo("Europe/Kyiv")).strftime("%d.%m.%Y %H:%M")

# === Чтение файла ===
with open(INPUT_FILE, "r", encoding="utf-8") as f:
    lines = f.read().splitlines()

filtered_lines = []
i = 0

while i < len(lines):
    line = lines[i]

    # Заголовок M3U
    if i == 0 and line.startswith("#EXTM3U"):
        filtered_lines.append(line)
        # Первый элемент/канал плейлиста - дата
        filtered_lines.append(f"#EXTINF:0,Дата формирования: {playlist_date}")
        filtered_lines.append("https://raw.githubusercontent.com/vasja76/playlist-generator/main/date.m3u8")

    # Поиск строк каналов
    elif line.startswith("#EXTINF"):
        # Извлекаем имя канала (всё после последней запятой)
        match = re.match(r'.*,\s*(.+)$', line)
        if match:
            channel_name = match.group(1).strip()
            if channel_name in CHANNELS:
                filtered_lines.append(line)
                # Добавляем #EXTGRP (если есть)
                if i + 1 < len(lines) and lines[i + 1].startswith("#EXTGRP"):
                    filtered_lines.append(lines[i + 1])
                    i += 1
                # Добавляем URL (следующая строка)
                if i + 1 < len(lines) and not lines[i + 1].startswith("#EXTINF"):
                    filtered_lines.append(lines[i + 1])

    i += 1

# === Сохраняем результат ===
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    f.write("\n".join(filtered_lines))

print(f"✅ Готово. {OUTPUT_FILE} успешно создан из {INPUT_FILE}.")
