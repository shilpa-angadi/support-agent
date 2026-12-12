# Changelog

2026-12-12 | initial build | keyless support ticket router: keyword-overlap retrieval over a 7-article KB -> intent + article + templated reply, fallback to human when nothing matches. 11 labelled tickets: routing accuracy 0.909 (10/11), 1 documented tie-break miss. Word-boundary matching (fixes substring double-count: charge vs charged). Gate floor 0.85. CI: lint / test (3.12+3.13) / eval / attribution / secrets.
