# LearnLoop
An offline SDG 4 study companion for students revising AI foundations.

## Run
Extract the folder and open index.html in Chrome or Edge. No installation or API key is required. For consistent progress storage, run python -m http.server 8000 --bind 127.0.0.1 inside this folder and visit http://127.0.0.1:8000 in the same browser each time.

## Try it
1. Ask “What is tokenization?” and compare with “Where is Paris?”.
2. Click Start practice. Pick “A list of font sizes” and check the corrective feedback.
3. Retry with “Past sales by date”. Neural networks should appear next.
4. Pass all four lessons, reload and check the counter. Reset before sharing a device.

## Design and limits
index.html contains the layout, styles, four lesson records and JavaScript. Each record includes keywords, a note and one question. The tutor counts distinct matching words and retrieves the highest scoring note. Ties or no matches prompt clarification. This rule-based prototype has no trained model or external chatbot API. It may miss synonyms and cannot interpret arbitrary questions. The first missed topic has priority, then the first unattempted topic. Passing four fixed questions does not establish mastery.

Only the latest four results persist in localStorage when available. Chat is temporary. Browsers can restrict storage for local files. No analytics or remote requests.

## Optional regression test
Install Python and run 'python -m pip install playwright' and 'python -m playwright install chromium'. Run 'python check.py' in this folder to test the interface and regenerate four PNG screenshots.
