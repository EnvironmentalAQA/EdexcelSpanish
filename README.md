# Pearson Edexcel A-level Spanish (9SP0) revision site

Built the same way as the other Stanley Studying Section sites: everything in `site/` is generated — never edit it by hand.

## Rebuild

```
python tools/fetch_edexcel.py                # papers, mark schemes, reports, transcripts, speaking booklets (June 2018 – June 2025); MP3s are linked, not copied
python tools/past.py --crops --pdfdata     # split every paper into questions; crops + print data (always pass both flags)
python build.py                            # whole site (add --no-pdf for a fast HTML-only build)
```

Preview: the `edxspan-site` launch configuration (port 8804).

## What is where

- `bank/topics.py` – 42 topics: the four themes (12 sub-themes), translation and grammar, all 13 literary texts and 12 films, speaking (Task 1, IRP).
- `bank/q_paper1.py` – listening (`audio=` transcript, read aloud on the site by the browser's Spanish voice; printed in the mark scheme), reading, translation into English (`TR`, one mark per section).
- `bank/q_paper2.py` – translation into Spanish and two essay titles per set work (50 marks, combined three-grid bands + AO4 content).
- `bank/q_speaking.py` – a stimulus card per sub-theme (A/B statements, teacher-examiner questions, indicative content) and IRP prompts.
- `bank/notes_spanish.py` – theme facts and vocabulary, grammar, notes per set work, quick checks.
- `gen/mocks.py` – Paper 1 = listening exactly 30 + reading exactly 30 + translation 20; Paper 2 = translation + an EITHER/OR pair for every work; Paper 3 = card + IRP.

Real Pearson papers, mark schemes and reports are © Pearson and linked for private revision; everything else is original.
