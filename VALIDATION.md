# Release validation checklist
1. Run unit tests and confirm five pass.
2. Upload sample.pdf; verify 3 pages and nonzero chunks.
3. Search for revenue; page 2 should be relevant. Ask annual revenue growth; expected 20% (100 to 120 million).
4. Ask retention policy; expected 30 days, page 3.
5. Ask CEO name; document does not specify it. Expect abstention.
6. Inspect cited excerpts; verify every factual claim against them. Record actual generation latency and tokens, not estimates.
7. Refresh/restart and reupload same PDF; verify history persists. Export JSON and clear history.
8. Capture screenshots using nonconfidential sample data. Do not include credentials.
9. Verify Git ignores .env, data, venv and MASTER_PROMPT.md; check staged files before committing.
10. Publish only after live checks pass. No benchmark claims until measured.
