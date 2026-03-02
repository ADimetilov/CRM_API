import psycopg2
import uvicorn
from datetime import date
from datetime import datetime,timedelta
from fastapi import FastAPI, status
from starlette.middleware.cors import CORSMiddleware
from class_post import *

conn = psycopg2.connect(dbname="CRM",user="postgres",password="123qweR%",host = "127.0.0.1",port="5432")
cursor = conn.cursor()
app = FastAPI(title="Services API")
app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_credentials = True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.get("/status",tags=['heart'])
def check_heart():
    return status.HTTP_200_OK

@app.post("/analitic/get/count")
def get_analitics_from(analitic_config:analitic_config):
    field = analitic_config.field
    if (int(field["suborg"]) == -1):
        del field["suborg"]
        analitic_config.keys.remove("suborg")
    query = f'''BEGIN TRANSACTION;
                SELECT COUNT(*) from public."Services"
                WHERE '''
    key_score = len(analitic_config.keys)
    score = 0
    for key in analitic_config.keys:
        score+=1
        if key == "suborg":
            if score == key_score:
                query += f'(SELECT "id_suborg" from public."Service" where "id" = "id_service")={field[key]};'
                continue
            else:
                query += f'(SELECT "id_suborg" from public."Service" where "id" = "id_service")={field[key]} AND '
                continue
        if key == "date_start":
            if score == key_score:
                query += f'\'{field[key]}\'>="date_start";'
                continue
            else:
                query += f'\'{field[key]}\'>="date_start" AND '
                continue
        if key == "date_end":
            if score == key_score:
                query += f'\'{field[key]}\'<="date_end";'
                continue
            else:
                query += f'\'{field[key]}\'<="date_end" AND '
                continue
        if score == key_score:
            query += f"{key} = {field[key]};"
        else:
            query += f"{key} = {field[key]} AND "  
    try:
        cursor.execute(query)
        result = cursor.fetchone()
        return result 
    except Exception as Error:
        cursor.execute("ROLLBACK;")
        return{
            'error': str(Error),
            'status': status.HTTP_400_BAD_REQUEST
        }
    
@app.post("/analitic/get/list")
def get_analitics_from(analitic_config:analitic_config):
    field = analitic_config.field
    if (int(field["suborg"]) == -1):
        del field["suborg"]
        analitic_config.keys.remove("suborg")
    query = f'''BEGIN TRANSACTION;
                SELECT id, (SELECT "name" from public."Service" where "id"="id_service") as name,
                (SELECT "status" from public."Status" where "id" = "id_status") as status,
                (SELECT "fio" from public."User" where "id" = "id_user_resp") as resp,
                (SELECT "fio" from public."User" where "id" = "id_user_cust") as cust,
                date_start, date_end, comment
                from public."Services"
                WHERE '''
    key_score = len(analitic_config.keys)
    score = 0
    for key in analitic_config.keys:
        score+=1
        if key == "suborg":
            if score == key_score:
                query += f'(SELECT "id_suborg" from public."Service" where "id" = "id_service")={field[key]};'
                continue
            else:
                query += f'(SELECT "id_suborg" from public."Service" where "id" = "id_service")={field[key]} AND '
                continue
        if key == "date_start":
            if score == key_score:
                query += f'\'{field[key]}\'>="date_start";'
                continue
            else:
                query += f'\'{field[key]}\'>="date_start" AND '
                continue
        if key == "date_end":
            if score == key_score:
                query += f'\'{field[key]}\'<="date_end";'
                continue
            else:
                query += f'\'{field[key]}\'<="date_end" AND '
                continue
        if score == key_score:
            query += f"{key} = {field[key]};"
        else:
            query += f"{key} = {field[key]} AND "  
    try:
        cursor.execute(query)
        result = cursor.fetchall()
        list_service_json = []
        for service in result:
            service_json = {
                "id":int,
                "name":str,
                "status":str,
                "resp":str,
                "cust":str,
                "date_start":str,
                "date_end":str,
                "comment":str
            }
            service_json["id"]=service[0]
            service_json["name"] = service[1]
            service_json["status"] = service[2]
            service_json["resp"] = service[3]
            service_json["cust"] = service[4]
            service_json["date_start"] = service[5]
            service_json["date_end"] = service[6]
            service_json["comment"] = service[7] if service[7] != None else ""
            list_service_json.append(service_json)
        return list_service_json
    except Exception as Error:
        cursor.execute("ROLLBACK;")
        return{
            'error': str(Error),
            'status': status.HTTP_400_BAD_REQUEST
        }
    

@app.post("/analitic/get/field")
def get_analitics_from(analitic_config:analitic_config):
    field = analitic_config.field
    is_all_suborg = False
    if (int(field["suborg"]) == -1):
        del field["suborg"]
        analitic_config.keys.remove("suborg")
        is_all_suborg = True
    keys = analitic_config.keys
    keys_list_json = []
    for key_ in keys:
        is_suborg_insert = False
        score = 0
        key_score = len(analitic_config.keys)
        if is_all_suborg==False:
            score+=1
            if (score != key_score):
                query = f'''BEGIN TRANSACTION;
                        SELECT COUNT(public."Service".id_suborg) FROM public."Services" JOIN public."Service" ON 
                        public."Services".id_service = public."Service".id and public."Service".id_suborg = {field[key_]} and '''
                is_suborg_insert = True
                
            else:
                query = f'''BEGIN TRANSACTION;
                        SELECT COUNT(public."Service"."id_suborg") FROM public."Services" JOIN public."Service" ON 
                        public."Services".id_service = public."Service".id and public."Service".id_suborg = {field[key_]};'''
                is_suborg_insert = True
        else:
            query = f'''BEGIN TRANSACTION;
                    SELECT COUNT (*) from public."Services"
                    WHERE '''
        for key in analitic_config.keys:
            score+=1
            if key == "date_start":
                if score == key_score:
                    query += f'\'{field[key]}\'>="date_start";'
                    continue
                else:
                    query += f'\'{field[key]}\'>="date_start" AND '
                    continue
            if key == "date_end":
                if score == key_score:
                    query += f'\'{field[key]}\'<="date_end";'
                    continue
                else:
                    query += f'\'{field[key]}\'<="date_end" AND '
                    continue
            if score == key_score:
                query += f"{key} = {field[key]};"
            else:
                if (key != "suborg" and is_suborg_insert):
                    query += f"{key} = {field[key]} AND "  
        try:
            print(query)
            cursor.execute(query)
            result = cursor.fetchone()
            key_json={
                "key":str,
                "value":int
            }
            key_json["key"] = key_
            key_json["value"] = result
            keys_list_json.append(key_json)
            is_suborg_insert = False
        except Exception as Error:
            cursor.execute("ROLLBACK;")
            return{
                'error': str(Error),
                'status': status.HTTP_400_BAD_REQUEST
            }
    return keys_list_json
        
    

if __name__ == "__main__":
    uvicorn.run(app,host="0.0.0.0",port=4433)