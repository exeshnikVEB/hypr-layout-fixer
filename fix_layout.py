#!/usr/bin/env python3
import sys
import subprocess
import time

def notify(message, title="HyprLayoutFixer"):
    try:
        subprocess.run(['notify-send', '-t', '2000', '-i', 'keyboard', title, message])
    except:
        pass

def main():
    # Проверка зависимостей
    for dep in ['wl-paste', 'wl-copy', 'wtype']:
        if subprocess.run(['which', dep], capture_output=True).returncode != 0:
            notify(f"Ошибка: {dep} не установлен!", "Ошибка HyprLayoutFixer")
            sys.exit(1)

    try:
        # Читаем выделенный текст (primary selection)
        result = subprocess.run(['wl-paste', '-p'], capture_output=True, text=True)
        selection = result.stdout
    except Exception as e:
        sys.exit(1)

    if not selection or not selection.strip():
        sys.exit(0)

    # Символы на английской и русской раскладках
    en = "qwertyuiop[]asdfghjkl;'zxcvbnm,./`QWERTYUIOP{}ASDFGHJKL:\"ZXCVBNM<>?~@#$^&"
    ru = "йцукенгшщзхъфывапролджэячсмитьбю.ёЙЦУКЕНГШЩЗХЪФЫВАПРОЛДЖЭЯЧСМИТЬБЮ,Ё\"№;:?"

    en_chars = sum(1 for c in selection if c in en)
    ru_chars = sum(1 for c in selection if c in ru)

    # Умное определение: если английских букв больше, переводим в русский. И наоборот.
    if en_chars >= ru_chars:
        trans = str.maketrans(en, ru)
        target_lang = "RU"
    else:
        trans = str.maketrans(ru, en)
        target_lang = "EN"

    fixed = selection.translate(trans)

    if fixed == selection:
        sys.exit(0)

    # Копируем исправленный текст в основной буфер обмена
    subprocess.run(['wl-copy'], input=fixed.encode('utf-8'))
    
    # Даем Wayland время обновить буфер обмена
    time.sleep(0.1)

    # Имитируем нажатие Ctrl+V (вставка из буфера поверх выделенного текста)
    subprocess.run(['wtype', '-M', 'ctrl', '-k', 'v', '-m', 'ctrl'])
    
    # Уведомляем об успешной замене
    # notify(f"Текст исправлен ({target_lang})")

if __name__ == '__main__':
    main()
