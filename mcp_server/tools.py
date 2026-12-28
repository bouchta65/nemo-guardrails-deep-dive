from datetime import datetime

def get_time():
    return datetime.now()

def add(param1:float,param2:float):
    return param1 + param2

def countwords(text:str):
    return len(text.split())