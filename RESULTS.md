# Live Verification Results (2026-12-29)

All 40 prototypes executed live: PASS=40 FAIL=0.

- T19 hardcore lexicons: VAD=44728+10073 MWE, VADER=7494, EmoLex=6453, Intensity=9899, Negators=15
- T19 edge cases: "a complete disaster of epic proportions" -> negative -0.850; "I am not happy about this at all!" -> negative -0.801
- T12 uses Bun + Effect nightly (`Effect.runPromise` -> `[1.160, 1.060, 1.180]`)
- T38 precedence bug found and fixed during live verification

Squawk channel: `nosubagent-todoban` (identity `inkling-2-mini#30476f8e`, status #164)
Aesthetik page: `/p/40-todo-live-status`
LG-* cross-ref: LG CX webOS TV 10.0.0.176, `lg-fast-routes` skill, `strawberrychips/product/lg/`
