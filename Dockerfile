FROM python:3.11-alpine

RUN mkdir /app
WORKDIR /app

ADD Pipfile /app
ADD Pipfile.lock /app
ADD bad_habit /app/bad_habit
ADD apps /app/apps
ADD manage.py /app
ADD gunicorn.conf.py /app

RUN pip install pipenv
RUN pipenv install --system --deploy --verbose
RUN python manage.py collectstatic

#ADD https://github.com/ufoscout/docker-compose-wait/releases/download/2.2.1/wait /wait
#RUN chmod +x /wait

EXPOSE 80
#CMD /wait && python manage.py migrate && gunicorn -c gunicorn.conf.py alsi_intranet.wsgi
CMD python manage.py migrate && gunicorn -c gunicorn.conf.py bad_habit.wsgi