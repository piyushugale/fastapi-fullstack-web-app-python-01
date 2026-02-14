https://www.youtube.com/watch?v=Lu8lXXlstvM&t=1s
[text](https://www.youtube.com/watch?v=Lu8lXXlstvM&t=1s)

------
NodeJS
------
npm install
npm start

You can now view frontend in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://192.168.56.1:3000
  

-------
FastAPI is a Python web framework designed for building fast and efficient backend APIs
-------
Starlette for handling web requests and 
Pydantic for data validation

The four types of REST APIs are 
- GET (retrieve data), 
- POST (create data), 
- PUT (update data), 
- DELETE (remove data)

Java web server - apache tomcat
Python web server - uvicorn

Fast API 
Requires webserver - uvicorn

Create virtual environment -
> python -m venv myenv
> myenv\Scripts\Activate.ps1
> deactivate 

pip install fastapi uvicorn
pip list <check downloaded dependencies >  

(myenv) PS C:\Users\piyus\OneDrive\Desktop\Piyush\ai-llm\fastapi-fullstack-web-app-python-01> pip list
Package           Version
----------------- -------
annotated-doc     0.0.4
annotated-types   0.7.0
anyio             4.12.1
click             8.3.1
colorama          0.4.6
exceptiongroup    1.3.1
fastapi           0.129.0
h11               0.16.0
idna              3.11
pip               21.2.3
pydantic          2.12.5
pydantic_core     2.41.5
setuptools        57.4.0
starlette         0.52.1
typing_extensions 4.15.0
typing-inspection 0.4.2
uvicorn           0.40.0


How to run different services on local system? - using different post numbers 
nodejs - http://localhost:3000
uvicorn - 
http://localhost:8000
http://localhost:8000/products
http://localhost:8000/docs (swagger ui)


REST - Representational State Transfer 

Frontend > Backend > Database

Client - Requests data 
Server - Responds with Current state of data - sending data in represenational format 

uvicorn main:app --reload 

Data Types --
Numeric : int, float, complex
Sequence: string, list, tuple
Mapping : dict
Boolean : bool

x = 50      # int
x = 60.5    # float
x = 2+3j    # complex

x = "Hello World"               # string
x = ["geeks", "for", "geeks"]   # list --> mutable - can be changed - list of items in cart 
x = ("geeks", "for", "geeks")   # tuple --> immutable - cannot change - list of passport numbers/ UAN numbers, etc

dict = { "name": "Jake", "age": 22 } # stored data in key:value pair format 
list of dictionaries
    [
        {},
        {},
        {}
    ]

SQLAlchemy: 
 - Model - represents the structure of the database table
 - The class 'Product' defined should exactly match with the 'Table' schema in the database.

ORM - Object Relational Mapping
 - allows us to interact with the database using Python objects instead of writing raw SQL queries.

Download PostgresSQL - https://www.postgresql.org/download/
Download PGAdmin - https://www.pgadmin.org/download/

> pip install sqlalchemy psycopg2

Dependency Injection - a design pattern that allows us to manage dependencies in a more flexible and modular way.

# Run Tests - pytest framework

math_utils.py
- tests/test_math_utils.py

(venv) PS C:\Users\piyus\OneDrive\Desktop\Piyush\ai-llm\fastapi-fullstack-web-app-python-01> pytest tests\test_math_utils.py -v
======================================================================================= test session starts =================
platform win32 -- Python 3.10.0, pytest-9.0.2, pluggy-1.6.0 -- C:\Users\piyus\AppData\Local\Programs\Python\Python310\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\piyus\OneDrive\Desktop\Piyush\ai-llm
configfile: pyproject.toml
plugins: anyio-4.10.0, langsmith-0.4.13
collected 4 items                                                                                                                                                                                    

tests\test_math_utils.py::test_add            PASSED  [25%] 
tests\test_math_utils.py::test_subtract       PASSED  [50%] 
tests\test_math_utils.py::test_divide         PASSED  [75%] 
tests\test_math_utils.py::test_divide_by_zero PASSED  [100%] 

======================================================================================== 4 passed in 0.07s =================