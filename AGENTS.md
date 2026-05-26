# AGENTS.md

## Project

Python 3.10+ Tkinter desktop app for pattern search and validation.  
**No external dependencies — stdlib only.**  
**No `re` module — all validation is hand-rolled.**

## Entrypoint

```bash
python main.py
```

## Modules

| File | Purpose |
|---|---|
| `main.py` | Tkinter GUI, class `App(tk.Tk)`, 3 tabs (search, form, automaton) |
| `patterns.py` | Validation rules: `validar_email`, `validar_telefono`, `validar_fecha`, `validar_url`, `validar_placa`, `validar_documento`, `validar_usuario`, `validar_password` |
| `scanner.py` | Tokenizer + `buscar_patrones()` — scans text for all pattern types |
| `automata.py` | DFA for email: states q0→q5, `validar_email_automata()` returns `(bool, trace_list)` |

## Test data

`casos_prueba.csv` — 12 documented test cases (manual verification, no test runner).

## Conventions

- Validation helpers use `es_digito()`, `es_letra()`, `es_alnum()`, `es_bisiesto()` (no stdlib equivalents)
- Date accepts `/` and `-` separators; auto-detects DD/MM/YYYY vs YYYY-MM-DD
- Phone: 7–13 digits after stripping `+() -`, optional country code
- Password: ≥8 chars, requires uppercase + lowercase + digit + symbol
- Plates: ABC123 (cars) or ABC12 (motorcycles), optional `-`
- DFA extension must be ≥2 chars to accept
- Tkinter event binding: `<KeyRelease>` triggers per-field validation
