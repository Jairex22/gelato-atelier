# Gelato Atelier — Django
## Ejecutar
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
$env:ADMIN_KEY="una-clave-segura"
python manage.py runserver
```
Abre http://127.0.0.1:8000 y /admin para el panel.
