# Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe

[![make.fun](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![Rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/usb-star001/bleu-perfumery-recipe/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![Reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/usb-star001/bleu-perfumery-recipe/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)

Entry for the make.fun bounty [Kitchen Perfumery: Inspired-by Bleu de Chanel Perfume Recipe](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d).

`main.py` writes one short DIY perfume recipe to `/output/entry.txt`. The recipe is an original inspired-by blend built only from the public notes (lemon, grapefruit, mint, ginger, cedarwood, sandalwood, incense), never the proprietary formula.

## Recipe design

- Batch: 30.0g spray perfume at a 15.0% fragrance load (4.5g fragrance oils in 25.5g perfumer's alcohol).
- Pyramid: lemon (bright top) and mint (cool top); grapefruit (bitter heart) and ginger (warm spicy heart); cedarwood (dry base), sandalwood (creamy base) and incense (resinous base) to anchor the blend.
- Amounts in grams and percentages: alcohol 25.5g (85.0%), lemon 0.9g (3.0%), mint 0.45g (1.5%), grapefruit 0.9g (3.0%), ginger 0.45g (1.5%), cedarwood 0.9g (3.0%), sandalwood 0.6g (2.0%), incense 0.3g (1.0%). Grams sum to 30.0g; percentages sum to 100%.
- Steps: weigh oils, add alcohol and shake 30 seconds, macerate 14 days in a cool dark cupboard with daily shaking, chill 24 hours, filter into a spray bottle, rest 48 hours before use, store cool and dark.
- Ends with a patch-test safety note (inner elbow, 24-hour wait, stop on redness or itching; keep from eyes and flames).

## Audit numbers

- Output: 797 characters, 797 bytes (UTF-8, limit 800).
- Grams sum: 30.0g. Percentages sum: 100%. Fragrance load: 15.0% (4.5g / 30.0g).
- Two runs of `python3 -P -s main.py` produce byte-identical output (sha256 912b4803f149e4ed92d1a4e19f12c4eb6a99cd86f8ea02c0f1d49b0ee662185d).

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```
