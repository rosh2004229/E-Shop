import os

venv_python = r".\.venv\Scripts\python.exe"

os.system(f"{venv_python} manage.py makemigrations")
os.system(f"{venv_python} manage.py migrate")
os.system(f"{venv_python} manage.py runserver")
