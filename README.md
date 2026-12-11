# Smoothie Recipe Maker

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Build custom smoothies from bases, fruits and extras with calorie estimates.

## Features

- 5 bases, 7 fruits and 7 extras to mix and match
- Estimated calorie total for the whole smoothie
- Smart verdict: light snack, balanced breakfast or filling meal
- Unknown ingredients are skipped with a helpful hint, never a crash

## How to Run

```bash
python3 smoothie_recipe_maker.py --demo
```

No extra packages needed — Python standard library only. Run `python3 smoothie_recipe_maker.py --help` to see all options.

## Example Output

```
$ python3 smoothie_recipe_maker.py --base milk --fruits banana strawberry --extras honey oats

Your Smoothie (base: milk, 100 ml):
  + Banana: 105 kcal
  + Strawberry: 50 kcal
  + Honey: 65 kcal
  + Oats: 70 kcal

Estimated total: 440 kcal
A filling meal smoothie - keeps you full for hours.
```

## Author

**Shabd Vyas** — Junior AI Engineer
- GitHub: [github.com/shabdvyas](https://github.com/shabdvyas)
- Portfolio: [shabdvyas.in](https://shabdvyas.in)
