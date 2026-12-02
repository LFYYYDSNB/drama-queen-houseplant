# Entry: drama-queen houseplant, one line. Prints the line exactly.
# Bounty: drama-queen houseplant.
import os

line = 'Day nine without water: I have begun photosynthesizing out of spite, and the fern next door is already writing my eulogy.'
out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as f:
    f.write(line)
print(line)
