"""
This file is only for commands to run on your system.
It uses Python's built-in venv module to create virtual environments named ENV1 and ENV2.
Create ENV1:
  Linux/macOS: python3 -m venv ENV1
  Windows: python -m venv ENV1
Activate ENV1:
  Linux/macOS: source ENV1/bin/activate
  Windows: ENV1\Scripts\activate
Install your desired pip packages, then save them:
  pip freeze > requirements.txt

Create ENV2:
  Linux/macOS: python3 -m venv ENV2
  Windows: python -m venv ENV2
Activate ENV2:
  Linux/macOS: source ENV2/bin/activate
  Windows: ENV2\Scripts\activate
Install packages from ENV1 using requirements.txt:
  pip install -r requirements.txt
"""
