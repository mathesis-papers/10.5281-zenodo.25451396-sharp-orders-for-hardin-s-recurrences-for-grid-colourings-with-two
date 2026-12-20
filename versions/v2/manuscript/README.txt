Sharp orders for Hardin's recurrences for grid colourings with two monochromatic edges
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build with Tectonic 0.17.0 using tectonic note.tex or run pdflatex note.tex
twice. The bibliography is part of note.tex.

Run python3 verify.py with Python 3.9 or later and SymPy 1.14.0. Enable
assertions (the Python default). The program requires no data files.
It enumerates labelled rows, checks the two matrix identities of Lemma 2
and the independence condition, and computes the table in Section 4.
The counts use heights 1 through 6, 6, 9, 12, 19, 24 and 49 respectively
at widths 1 through 7. The orders are 3, 3, 6, 9, 16, 21 and 46.
The last nonzero width-six residual is -672302592 at height 23.
Section 5 links the Lean proofs for the width-six recurrence and
Barker's two width-two formulas.
