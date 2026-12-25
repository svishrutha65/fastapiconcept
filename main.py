from fastapi import FastAPI #fastapi is a python framework to build APIs and FastAPI is a class in fastapi module to create an instance of the API
import json #pythyon's built-in module to work with json files 


app=FastAPI() 
def load_data():
    with open('patient.json','r') as f: #syntax is with open('filename','mode') as variable_name: where filename is the name of the file to be opened, mode is the mode in which the file is to be opened and variable_name is the name of the variable that will be used to refer to the file object
        data=json.load(f) # used to load the data from the json file and convert it into a python dictionary
        return data

    
 #1st endpoint   
@app.get("/")
def hello():
    return {"message": "Hello, World!"}


#2nd endpoint
@app.get('/about')
def about():
    return{'message':'campus is an education platform where you can learn ai'}


#3rd endpoint
@app.get('/patient')
def get_patient():
    return load_data()


#4th endpoint
@app.get('/view')
def view():
     data= load_data()

     return data


#### type uvicorn main:app --reload in terminal to run the api and then go to http://