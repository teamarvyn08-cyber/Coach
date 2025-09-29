
Coach.AI v2 - Personal sports training assistant (improved)
==========================================================

What's new in v2
- Improved equipment parsing: supports comma-separated lists, partial matches and synonyms (e.g., 'bands' matches 'resistance bands', '10kg' matches '10 kg').
- Difficulty levels added to drills (Beginner / Intermediate / Advanced) and can be filtered.
- Expanded drills database with more entries across sports.
- Frontend 'Save favorite' feature using localStorage so users can save drills locally in their browser.

How to run (local)
1. Ensure you have Python 3.8+ installed.
2. Create and activate a virtual environment:
   python -m venv venv
   source venv/bin/activate   # mac/linux
   venv\Scripts\activate    # windows
3. Install Flask:
   pip install flask
4. Run the app:
   python app.py
5. Open http://127.0.0.1:5000 in your browser.

Next steps you can ask me to add (I can implement now):
- Replace the local generator with OpenAI API integration for richer drill generation.
- Add user accounts + server-side persistence for favorites and progress tracking.
- Add video links and difficulty progression plans.
- Deploy to a cloud host (Render, Fly, or Heroku).

