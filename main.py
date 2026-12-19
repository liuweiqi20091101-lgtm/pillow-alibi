import os
line = "Your Honor, I merely held his head; the alarm clock is the one who whispered 'five more minutes' in a voice he trusted."
try:
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w').write(line)
except OSError:
    pass
print(line)
