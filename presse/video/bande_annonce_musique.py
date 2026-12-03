# Musique originale de la bande-annonce (60 s) : hard rock / glam metal West Coast 1988, en mi, 138 bpm.
# Moteur et instruments de moteur/outils/musique_metal.py (synthèse pure, aucun échantillon).
import sys, wave, shutil
from pathlib import Path
sys.path.insert(0, '/home/user/bash_shell_script/ANARCHY KNUCKLES/moteur/outils')
import musique_metal as mm, musique_rock as r
riff = ['x0 x0 . x0 x0 . o3 - x0 x0 . x0 o5 - o3 -', 'x0 x0 . x0 x0 . o7 - x0 x0 . x0 o10 - o7 -']
refr = 'o0 - - - x0 x0 o0 - - - x0 x0 o0 - x0 x0'
M = mm.Morceau(0, [
    dict(bpm=138, mes=2, accords=[(0, '5')], riff='o0 - - - - - - - - - - - - - - -', basse='rondes', bat='toms', china=True),     # intro : accord tenu + toms (logo)
    dict(bpm=138, mes=8, accords=[(0, '5')], riff=riff, basse='riff', bat='rock', gated=True),                                       # riff (histoire)
    dict(bpm=138, mes=4, accords=[(0, 'm'), (8, 'M'), (10, 'M'), (10, 'M')], riff=refr, suit_accords=True, basse='croches', bat='rock', gated=True, clavier='synthe'),
    dict(bpm=138, mes=8, accords=[(0, 'm'), (8, 'M'), (5, 'M'), (10, 'M')], riff='x0 x0 x0 x0 x0 x0 x0 x0 o0 - - - x0 x0 o0 -', suit_accords=True, basse='doubles', bat='double', jumeau=-3,
         solo='~12:4 15:4 17:4 19:4 | ~20:8 19:4 17:4 | 15:2 17:2 19:2 20:2 22:2 20:2 19:2 17:2 | ~19:16 |'
              ' 12:1 15:1 17:1 19:1 22:1 19:1 17:1 15:1 12:4 15:4 | 17:2 19:2 20:2 22:2 ~24:8 | 22:2 20:2 19:2 17:2 15:2 12:2 10:2 12:2 | ~12:16'),
    dict(bpm=138, mes=6, accords=[(0, 'm'), (8, 'M'), (10, 'M'), (10, 'M'), (0, '5'), (0, '5')], riff=refr, suit_accords=True, basse='croches', bat='rock', gated=True, clavier='synthe',
         solo='12:6 15:2 17:4 19:4 | ~20:12 19:4 | 17:6 15:2 12:8 | ~15:16 | ~12:32'),
    dict(bpm=138, mes=6, accords=[(0, '5')], riff='o0 - - - - - - - - - - - - - - -', basse='rondes', bat='rien'),                   # accord final qui résonne (écran de fin)
])
M.rendu('bande_annonce', dict(gain=11, niveaux={'gtr': .55, 'lead': .42, 'kik': .38, 'sn': .44}))
shutil.move(str(r.R / 'musique/metal/bande_annonce.wav'), '/tmp/claude-0/-home-user/9c2ceff6-22a3-5461-b2e4-9c80adaa45f6/scratchpad/musique_ba.wav')
