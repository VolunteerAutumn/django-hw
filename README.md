markdown
# check python
```
python --version
```

# virtual environment
```
python -m venv .env
```

# Activating venv, testing django
```
.env/Scripts/activate
deactivate
python -m pip install Django
```

# Save packets
```
pip freeze > requirements.txt
```

# To start
```
cd atb
python manage.py runserver
```

# How to clone from git
```
git clone github.com
cd django-hw
python -m venv .env
.env/Scripts/activate
pip install -r requirements.txt
cd atb
python manage.py runserver
```

# How to update repo
```
git add .
git commit -m "update"
git push
```

# Working with BD Postgres
```
pip install psycopg2-binary

```

# Working users
