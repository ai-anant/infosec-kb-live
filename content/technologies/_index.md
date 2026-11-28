---
title: "Technology"
kind: "technologies"
lede: "How the things underneath actually work — the radio, the handshake, the protocol — and what each layer of that mechanism gives an attacker and a defender."
---

Device pages answer "what is this box and what goes wrong with it". These pages go one level down and
answer "how does the mechanism work", because almost every security control is a property of the
protocol rather than a setting in a menu.

The pattern is the same on every page. **How it works** walks the mechanism in the order it happens:
the association, the handshake, the record, the resolution. Then **the layers you can attack** maps
the mechanism to where it is weak. Then the pairs at the bottom: what somebody does, and what stops
it.

Read one of these when a control on a device page seems arbitrary. "Turn off WPS" is not folklore —
it is a specific weakness in how the PIN is exchanged, and this is where that lives.
