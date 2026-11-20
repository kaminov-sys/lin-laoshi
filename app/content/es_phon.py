# -*- coding: utf-8 -*-
"""Spanish syllabification + stress, used to build the pronunciation guide (e.g. 'es·ta·CIÓN')."""
import re

VOWELS = set("aeiouáéíóúü")
STRONG = set("aeoáéóíú")            # accented i/u break a diphthong, so they count as strong
INSEP = {"pl", "pr", "bl", "br", "fl", "fr", "gl", "gr", "cl", "cr", "dr", "tr", "kl", "kr"}
ACCENTED = set("áéíóú")
UNSTRESSED = {"el", "la", "los", "las", "lo", "me", "te", "se", "nos", "mi", "tu", "su", "de", "a", "en", "y", "que", "por", "con", "un"}


def _units(word):
    w, i, out = word.lower(), 0, []
    while i < len(w):
        two = w[i:i + 2]
        if two in ("ch", "ll", "rr"):
            out.append(two); i += 2; continue
        if two in ("qu", "gu") and i + 2 < len(w) and w[i + 2] in "eéií":
            out.append(two); i += 2; continue
        out.append(w[i]); i += 1
    return out


def syllabify(word):
    u = _units(word)
    n = len(u)
    if n == 0:
        return []
    kind = []
    for i, x in enumerate(u):
        if x in VOWELS:
            kind.append("V")
        elif x == "y" and (n == 1 or (i > 0 and (i == n - 1 or u[i + 1] not in VOWELS))):
            kind.append("V")
        else:
            kind.append("C")
    groups, i = [], 0
    while i < n:
        if kind[i] == "V":
            j = i + 1
            while j < n and kind[j] == "V":
                j += 1
            s = i
            for k in range(i + 1, j):
                if u[k - 1] in STRONG and u[k] in STRONG:
                    groups.append((s, k)); s = k
            groups.append((s, j))
            i = j
        else:
            i += 1
    if not groups:
        return [word.lower()]
    cuts = []
    for (a1, b1), (a2, b2) in zip(groups, groups[1:]):
        c = a2 - b1
        if c == 0:
            cuts.append(a2)
        elif c == 1:
            cuts.append(b1)
        elif c == 2:
            cuts.append(b1 if u[b1] + u[b1 + 1] in INSEP else b1 + 1)
        elif c == 3:
            cuts.append(b1 + 1 if u[b1 + 1] + u[b1 + 2] in INSEP else b1 + 2)
        else:
            cuts.append(b1 + 2)
    out, prev = [], 0
    for c in cuts:
        out.append("".join(u[prev:c])); prev = c
    out.append("".join(u[prev:]))
    return out


def stress_index(syls, word):
    for i, s in enumerate(syls):
        if any(ch in ACCENTED for ch in s):
            return i
    if len(syls) == 1:
        return 0
    return len(syls) - 2 if word.lower()[-1] in "aeiouns" else len(syls) - 1


def pron(term):
    """'la estación' -> 'la es·ta·CIÓN'. Monosyllables stay lower-case (stress is trivial)."""
    words = []
    for raw in term.split():
        w = re.sub(r"[¿¡?!.,;:«»\"()—-]", "", raw)
        if not w:
            continue
        syl = syllabify(w)
        if len(syl) == 1:
            words.append(syl[0])
            continue
        k = stress_index(syl, w)
        words.append("·".join(s.upper() if i == k else s for i, s in enumerate(syl)))
    return " ".join(words)


def tokenize(sentence):
    """Split a Spanish sentence into word and punctuation tokens. A *marked span* stays one token."""
    out = []
    for part in re.split(r"(\*[^*]+\*)", sentence):
        if not part:
            continue
        if part.startswith("*"):
            out.append(part.strip("*"))
            continue
        for w in part.split():
            lead = re.match(r"^[¿¡—\"«(]+", w)
            if lead:
                out += list(lead.group(0)); w = w[lead.end():]
            trail = re.search(r"[?!.,;:»\")…]+$", w)
            core = w[:trail.start()] if trail else w
            if core:
                out.append(core)
            if trail:
                out += list(trail.group(0))
    return out


if __name__ == "__main__":
    for t in ["hola", "gracias", "la estación", "perro", "el ordenador", "inglés", "playa", "guitarra", "queso", "agua",
              "pingüino", "Europa", "teléfono", "ciudad", "reunión", "el aeropuerto", "leer", "también", "examen", "hoy",
              "muy", "estoy", "ayer", "construir", "la contraseña", "el proveedor", "día", "país", "por favor", "buenos días"]:
        print("%-16s %s" % (t, pron(t)))
    print(tokenize("¿*Dónde* está el baño?"), tokenize("Muchas *gracias*, amigo."))
