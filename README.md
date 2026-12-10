# Privacy Awareness Checker

A different beginner-friendly Data & Privacy project using Python, Flask, HTML, CSS and SQLite.

## Features
- Select a category of personal information.
- Display a simplified risk level: Low, Medium, High or Very High.
- Show a practical safety tip.
- Save the last 10 checks in SQLite.
- View and clear check history.
- Responsive HTML/CSS interface.

## Run on Windows
1. Extract the ZIP.
2. Open Command Prompt in this folder.
3. Run `py -m pip install -r requirements.txt`
4. Run `py app.py`
5. Open http://127.0.0.1:5000

## Run on macOS/Linux
Run `python3 -m pip install -r requirements.txt`, then `python3 app.py`.
Open http://127.0.0.1:5000.

## Sample input/output
Select `Password` and click Check privacy level.
Expected result: `Very High Risk`.
Safety tip: Never share passwords. Use a unique, strong password for every account.
Select `Favourite colour` to see a Low Risk example.

## File explanation
- `app.py`: Flask routes, risk rules, SQLite setup and history saving.
- `templates/index.html`: web page and input form.
- `static/style.css`: page design and responsive styling.
- `requirements.txt`: Flask dependency.
- `privacy_checker.db`: created automatically when the app starts.

## Possible errors
- Flask not found: install with `python -m pip install -r requirements.txt`.
- Python not recognized: install Python and enable PATH, or use `py app.py`.
- Port already in use: change `app.run(debug=True)` to `app.run(debug=True, port=5001)`.
- Template not found: keep `index.html` inside the `templates` folder.
- CSS not loading: keep `style.css` inside `static` and refresh the browser.

## Safety note
This is an educational example, not a real security scanner or legal privacy assessment. Never type real passwords or personal information. Debug mode is for local development only.
