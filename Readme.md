# Bad Habit Server

A mobile tracker app that will help users to stop their bad habits.
This is the backend server which exposes a REST api.

### Tech Stack

- Python 3.11
- Django (Web Framework)
- Django Rest Framework (For extending REST API capabilities)
- Django Rest Knox (For handling the token)
- Django Debug Toolbar (For development)
- Github Actions for running tests whenever the branches **main** or **release** are targeted
- Docker
- CapRover as a container manager (Opensource PaaS - https://caprover.com/)
- PostgreSQL as a Database
- Pipenv for handling python dependencies
- DRF Spectacular for generating the Swagger documentation

## Apps

### Currency

Managing all the currency related models. Currently only contains ***Currency***

### Habits

Managing all the models related to the habits the user creates for tracking. As for models:

- HabitTemplate: Some templates or samples that are provided to the user, that can be used for creating the habits.
- Habit: The habit created by the user, is associated to the user himself.

### Progress

Handles and tracks the progress of the user with the created Habit. Regarding the models:

- ProgressRecord: Associated directly with the Habit created by the user. There will always be a Progress record associated to the Habit, but a future feature might be that a Habit can be restarted (once finished), so a new ProgressRecord will be created and associated to the same Habit without losing the association with the previous one. 
- ProgressFailureHistory: Associated with the ProgressRecord, it is a history list of all the times the user failed and did the bad habit again. Each failure is associated with the ProgressRecord and with a Habit.

### Profile

Will contain all the User, Accounts, Profile and Groups models, views, etc.

- UserAccount, subclass of the AbstractUser
- UserProfile, associated with the UserAccount. Will be used to store more information regarding the user app settings and information. For now it only contains a simple `is_premium` property.

The authentication and authorization handling is still **WIP**, the main idea is handling it using Google OAuth and Apple Login, but for the moment some draft flows have been created to allow the registration using fake emails and also login using this registered emails, which would provide the user with the authentication token. As of now its enough for the apps to continue working, later there will be more emphasis in the security aspect with better workflows.

### Future Apps/Ideas

There will be a implementation of Goal/Milestone system that will allow us to send the users that reach certain goals some notification congratulating them. This is still **WIP**, but the initial idea is to use something like Django Celery to run some tasks that will allow the app to know which users have reach a goal in the day or whenever we run the checking. Also this will require the implementation of push notifications in the server.

### For Installation in a local computer
- Clone the repo
- Install the dependencies using Pipenv or other virtual environment
- run Python manage.py migrate
- run Python manage.py runserver

### Swagger doc:

Once deployed the swagger documentation should be in this path: /api/schema/swagger-ui

Testing URL for swagger: https://badhabit-server-test.server.badhabit.rareparrot.io/api/schema/swagger-ui/
