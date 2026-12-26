# Caught Red-Pawed: The Guilty Dog Christmas Dinner

[![make.fun · u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![rank](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/achields/guilty-dog-christmas-dinner-20261226/rank.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)
[![reward](https://make.fun/badge/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d/achields/guilty-dog-christmas-dinner-20261226/reward.svg)](https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d)

One funny picture for the Make.fun contest
<https://make.fun/bounty/u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d>:
a golden dog in a gold paper crown, caught red-handed at the Christmas
table beside a ruined dinner — toppled turkey, scattered roast potatoes,
Brussels sprouts and peas, cranberry sauce and gravy smeared across its
muzzle and paws, one paw raised in protest — staring at the camera with
huge, wide, fake-innocent eyes. The joke needs no caption: the mess, the
sauce and the expression tell the whole story at a glance.

## How to run

```sh
python3 main.py
```

Writes the picture to `/output/entry.png` (a 1024x1024 JPEG, under the
1 MiB gate limit) and self-verifies its header, dimensions, size and
sha256 before printing an OK line. Set `MAKEFUN_OUTPUT_DIR` to write
somewhere else, e.g. `MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py`.

`guilty-dog.jpg` is the original generated artwork shipped in this repo;
`main.py` copies it byte-for-byte so every run produces the same entry.
