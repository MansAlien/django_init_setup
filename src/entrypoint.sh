#! /bin/sh

# echo "Running makemigrations......."
# python manage.py makemigrations --noinput

# echo "Running migrations......."
# python manage.py migrate --noinput

# echo "Running commands......."
# python manage.py students_seed 
# python manage.py managers_seed 

echo "starting server........"
python manage.py runserver 0.0.0.0:8000

