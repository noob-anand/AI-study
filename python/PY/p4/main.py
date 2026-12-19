import pyautogui
import pyperclip
import time
from client import generate_text

time.sleep(2)

pyautogui.click(1170, 1027)
text = ""
for _ in range(5):
    pyautogui.moveTo(1107, 250)

    pyautogui.mouseDown(button='left')

    pyautogui.moveTo(1107, 980, duration=1)

    pyautogui.mouseUp(button='left')

    pyperclip.copy("")

    time.sleep(0.2)
    pyautogui.hotkey('ctrl', 'c')

    text = pyperclip.paste().strip()

    print(repr(text))

    if text:
        break

print("Copied text:")
print(repr(text))

if not text:
    print("Nothing was copied.")
    exit()

prompt = f"""
Message:
{text}

Write a short natural reply to this message.
Return only the reply.
"""

replie = generate_text(prompt).strip()

print("\nGemini Reply:\n")
print(replie)

pyperclip.copy(replie)

time.sleep(0.5)

# pyautogui.click(1170, 1027)
pyautogui.click(797, 972)

time.sleep(0.2)
pyautogui.hotkey('ctrl', 'v')
time.sleep(0.2)
pyautogui.press('enter')