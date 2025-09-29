
from flask import Flask, request, jsonify, render_template
import json, os, re

app = Flask(__name__)

DATA_PATH = os.path.join(os.path.dirname(__file__), 'drills.json')
with open(DATA_PATH) as f:
    DRILLS_DB = json.load(f)

def normalize_list(s):
    if not s:
        return []
    # split by comma and whitespace, strip, lowercase
    parts = [p.strip().lower() for p in re.split(r',|;', s) if p.strip()]
    return parts

def equipment_matches(drill_equipment, user_equipment):
    # drill_equipment: string like "dumbbell, 10kg dumbbells"
    # user_equipment: string input by user; supports comma-separated list
    drill_list = normalize_list(drill_equipment)
    user_list = normalize_list(user_equipment)
    # If drill requires no equipment, it's always matchable
    if any(d in ('none','no equipment','') for d in drill_list):
        return True
    # If user says none but drill requires equipment -> no match
    if not user_list or all(u in ('none','') for u in user_list):
        return False
    # Exact or partial match: if any drill item is contained in any user item or vice versa
    for de in drill_list:
        for ue in user_list:
            if de == ue:
                return True
            if de in ue or ue in de:
                return True
            # numeric tolerance: match '10kg' with '10 kg' or '10kg dumbbells'
            de_norm = de.replace(' ', '')
            ue_norm = ue.replace(' ', '')
            if de_norm in ue_norm or ue_norm in de_norm:
                return True
    return False

@app.route('/')
def index():
    # collect unique difficulties and goals for UI
    goals = sorted({d.get('goal') for sport in DRILLS_DB for d in DRILLS_DB[sport]})
    difficulties = sorted({d.get('difficulty') for sport in DRILLS_DB for d in DRILLS_DB[sport]})
    return render_template('index.html', sports=sorted(DRILLS_DB.keys()), goals=goals, difficulties=difficulties)

@app.route('/api/drills', methods=['GET','POST'])
def get_drills():
    data = request.json or {}
    sport = (data.get('sport') or '').strip()
    goal = (data.get('goal') or '').strip()
    equipment = (data.get('equipment') or '').strip()
    difficulty = (data.get('difficulty') or '').strip()

    results = []
    if sport and sport in DRILLS_DB:
        candidates = DRILLS_DB[sport]
    else:
        candidates = [d for sportname in DRILLS_DB for d in DRILLS_DB[sportname]]

    for d in candidates:
        if goal and d.get('goal','').lower() != goal.lower():
            continue
        if difficulty and d.get('difficulty','').lower() != difficulty.lower():
            continue
        if equipment and not equipment_matches(d.get('equipment',''), equipment):
            continue
        results.append(d)

    if not results:
        approx = candidates[:3]
        ai_gen = generate_drill(sport or 'General', goal or 'General', equipment or 'None', difficulty or 'Intermediate')
        return jsonify({
            'results': approx,
            'message': 'No exact matches — returning approximate matches plus a generated drill.',
            'generated': ai_gen
        })
    return jsonify({'results': results})

def generate_drill(sport, goal, equipment, difficulty):
    title = f"{difficulty} {goal.capitalize()} Booster for {sport}"
    desc = f"A {difficulty.lower()} {goal.lower()}-focused drill for {sport}. Use {equipment if equipment else 'no equipment'}; 3 rounds of 45s work / 30s rest. Focus on progressive overload and consistent form."
    return {'title': title, 'goal': goal, 'equipment': equipment or 'None', 'description': desc, 'difficulty': difficulty}

if __name__ == '__main__':
    app.run(debug=True, port=5000)
