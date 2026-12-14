# MathAtlas — формалізація в Lean 4

Теореми з нотаток `vault/` у Lean 4 + mathlib. Один файл на параграф:
`MathAtlas/Analysis/Ch01/Sets.lean` ↔ §01.01 тощо. Простір імен — `Atlas.An0101`, `Atlas.An0102`, …

```powershell
cd lean
lake exe cache get   # скомпільований mathlib (один раз)
lake build
```

У нотатках формалізація згадується в блоці `[!lean]`; `mathkit check` перевіряє, що названі там
теореми справді є в цих файлах.
