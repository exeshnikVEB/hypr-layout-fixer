#!/usr/bin/env python3
import sys
import subprocess
import time

def main():
    try:
        # Читаем выделенный текст (primary selection)
        result = subprocess.run(['wl-paste', '-p'], capture_output=True, text=True)
        selection = result.stdout
    except Exception as e:
        sys.exit(1)

    if not selection:
        sys.exit(0)

    # Символы на английской и русской раскладках
    en = "qwertyuiop[]asdfghjkl;'zxcvbnm,./`QWERTYUIOP{}ASDFGHJKL:\"ZXCVBNM<>?~@#$^&"
    ru = "йцукенгшщзхъфывапролджэячсмитьбю.ёЙЦУКЕНГШЩЗХЪФЫВАПРОЛДЖЭЯЧСМИТЬБЮ,Ё\"№;:?"

    en_chars = sum(1 for c in selection if c in en)
    ru_chars = sum(1 for c in selection if c in ru)

    # Умное определение: если английских букв больше, переводим в русский. И наоборот.
    if en_chars >= ru_chars:
        trans = str.maketrans(en, ru)
    else:
        trans = str.maketrans(ru, en)

    fixed = selection.translate(trans)

    if fixed == selection:
        sys.exit(0)

    # Копируем исправленный текст в основной буфер обмена
    subprocess.run(['wl-copy'], input=fixed.encode('utf-8'))
    
    # Даем Wayland время обновить буфер обмена
    time.sleep(0.1)

    # Имитируем нажатие Ctrl+V (вставка из буфера поверх выделенного текста)
    subprocess.run(['wtype', '-M', 'ctrl', '-k', 'v', '-m', 'ctrl'])

if __name__ == '__main__':
    main()
