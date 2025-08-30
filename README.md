# Georgia Tourism Center

This website is built with Django.

## Project Summary

The website displays travel news, attractions, food, shopping, and travel guides. The Georgia Tourist Center app has implemented a complex but simple usage for filtering the attractions that you want which include find all, find by region, by category, by type, by rating, by likes and by views.You can mixed and matched the criteria. It also provide a simple search box where users can type the key word that they want and it will match the attractions to the titles and descriptions which contains those key words. Users can filter Users can add and remove their want to go list. They can print the list or access the list on the go.

## Running this project

To get this project up and running you should start by having Python installed on your computer. It's advised you create a virtual environment to store your projects dependencies separately. You can install virtualenv with

Remove emv folder when move to other pc

```
pip install virtualenv
```

Download this project and open it in your editor of choice. In a terminal (mac/linux) or windows terminal, run the following command in the base directory of this project

```
virtualenv env
```

That will create a new folder `env` in your project directory. Next activate it with this command on mac/linux:

```
source env/bin/activate
```

Then install the project dependencies with

```
pip install -r requirements.txt
```

Now you can run the project with this command

```
python manage.py runserver
```
