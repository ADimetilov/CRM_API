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

@app.get("/status",tags=['heart'])
def check_heart():
    return True

@app.post("/user/auth")
def auth_user(data:user_auth):
    try:
        cursor.execute(f'''BEGIN TRANSACTION;
                       SELECT "upassword","activity" from public."User" where "ulogin" = '{data.login}';''')
        result = cursor.fetchone()
        password = result[0]
        activity = result[1]
        if (str(password) == data.password and activity == True):
            return True
        else:
            return False
    except Exception as Error:
        cursor.execute("ROLLBACK;")
        return{
            'error': str(Error),
            'status': status.HTTP_400_BAD_REQUEST
        }

@app.get("/organization")
def get_organization(id:int):
    try:
        cursor.execute(f'''BEGIN TRANSACTION;
                       SELECT "id", "name", "info" from public."Suborg" WHERE "id" = {id};''')
        result = cursor.fetchone()
        cursor.execute(f'''BEGIN TRANSACTION;
                       SELECT COUNT(*) from public."User" WHERE "id_suborg" = {id};''')
        value = cursor.fetchone()
        json_return = {
            "id":int,
            "name":str,
            "info":str,
            "value":int
        }
        json_return["id"] = result[0]
        json_return["name"] = result[1]
        json_return["info"] = result[2]
        json_return["value"] = value[0]
        return json_return
    except Exception as Error:
        cursor.execute("ROLLBACK;")
        return{
            'error': str(Error),
            'status': status.HTTP_400_BAD_REQUEST
        }

@app.get("/organization/all")
def get_all_organization():
    try:
        cursor.execute(f'''BEGIN TRANSACTION;
                       SELECT * from public."Suborg";''')
        result = cursor.fetchall()
        json_suborg_list = []
        for suborg in result:
            suborg_json = {
                "id":int,
                "name":str,
                "info":str
            }
            suborg_json["id"] = suborg[0]
            suborg_json["name"] = suborg[1]
            suborg_json["info"] = suborg[2]
            json_suborg_list.append(suborg_json)
        return json_suborg_list
    except Exception as Error:
        cursor.execute("ROLLBACK;")
        return{
            'error': str(Error),
            'status': status.HTTP_400_BAD_REQUEST
        }
    
@app.get("/organization/service")
def get_all_service(id:int):
    try:
        cursor.execute(f'''BEGIN TRANSACTION;
                       SELECT "id","name",(SELECT "format" from public."Format" where "id" = "id_format") as format,"term" from public."Service" where "id_suborg" = {id};''')
        result = cursor.fetchall()
        json_service_list = []
        for service in result:
            service_json = {
                "id":int,
                "name":str,
                "format":str,
                "term":str
            }
            service_json["id"]=service[0]
            service_json["name"] = service[1]
            service_json["format"] = service[2]
            service_json["term"] = service[3]
            json_service_list.append(service_json)
        return json_service_list
    except Exception as Error:
        cursor.execute("ROLLBACK;")
        return{
            'error': str(Error),
            'status': status.HTTP_400_BAD_REQUEST
        }

@app.get("/organization/users")
def get_all_service(id:int):
    try:
        cursor.execute(f'''BEGIN TRANSACTION;
                       SELECT "id","fio", (Select "role" from public."Role" where "id" = "id_role") as role, "date_registr","mail","phone" from public."User"
                       WHERE "id_suborg" = {id};''')
        result = cursor.fetchall()
        json_user_list = []
        for user in result:
            user_json = {
                "id":user[0],
                "fio":user[1],
                "role":user[2],
                "date_registr":user[3],
                "mail":user[4],
                "phone":user[5]
            }
            json_user_list.append(user_json)
        return json_user_list
    except Exception as Error:
        cursor.execute("ROLLBACK;")
        return{
            'error': str(Error),
            'status': status.HTTP_400_BAD_REQUEST
        }
    
@app.get("/service/all")
def get_all_service():
    try:
        cursor.execute(f'''BEGIN TRANSACTION;
                       SELECT "id","name","id_suborg" from public."Service";''')
        result = cursor.fetchall()
        json_service_list = []
        for service in result:
            service_json = {
                "id":int,
                "name":str,
                "id_suborg":int
            }
            service_json["id"]=service[0]
            service_json["name"] = service[1]
            service_json["id_suborg"] = service[2]
            json_service_list.append(service_json)
        return json_service_list
    except Exception as Error:
        cursor.execute("ROLLBACK;")
        return{
            'error': str(Error),
            'status': status.HTTP_400_BAD_REQUEST
        }
    
@app.get("/service/all/list")
def get_all_service():
    try:
        cursor.execute(f'''BEGIN TRANSACTION;
                       SELECT "id","name",(SELECT "name" from public."Suborg" where "id" = "id_suborg") as suborg from public."Service";''')
        result = cursor.fetchall()
        json_service_list = []
        for service in result:
            service_json = {
                "id":int,
                "name":str,
                "suborg":str
            }
            service_json["id"]=service[0]
            service_json["name"] = service[1]
            service_json["suborg"] = service[2]
            json_service_list.append(service_json)
        return json_service_list
    except Exception as Error:
        cursor.execute("ROLLBACK;")
        return{
            'error': str(Error),
            'status': status.HTTP_400_BAD_REQUEST
        }
    
@app.get("/service/all/user_resp")
def get_all_service_for_user(id:int):
    try:
        cursor.execute(f'''BEGIN TRANSACTION;
                       SELECT "id",(Select "name" from public."Service" where "id" = "id_service") as name,
                       (Select "status" from public."Status" where "id" = "id_status") as status,"date_start" from public."Services"
                       WHERE "id_user_resp" = {id};''')
        result = cursor.fetchall()
        json_service_list = []
        for service in result:
            service_json = {
                "id":int,
                "name":str,
                "status":str,
                "date_start":str
            }
            service_json["id"]=service[0]
            service_json["name"] = service[1]
            service_json["status"] = service[2]
            service_json["date_start"] = service[3]
            json_service_list.append(service_json)
        return json_service_list
    except Exception as Error:
        cursor.execute("ROLLBACK;")
        return{
            'error': str(Error),
            'status': status.HTTP_400_BAD_REQUEST
        }
    
@app.get("/service/all/user_cust")
def get_all_service_for_user(id:int):
    try:
        cursor.execute(f'''BEGIN TRANSACTION;
                       SELECT "id",(Select "name" from public."Service" where "id" = "id_service") as name,
                       (Select "status" from public."Status" where "id" = "id_status") as status,
                       "date_start",
                       (Select "fio" from public."User" where "id" = "id_user_resp") as rest from public."Services"
                       WHERE "id_user_cust" = {id};''')
        result = cursor.fetchall()
        json_service_list = []
        for service in result:
            service_json = {
                "id":int,
                "name":str,
                "status":str,
                "date_start":str,
                "resp":str
            }
            service_json["id"]=service[0]
            service_json["name"] = service[1]
            service_json["status"] = service[2]
            service_json["date_start"] = service[3]
            service_json["resp"] = service[4]
            json_service_list.append(service_json)
        return json_service_list
    except Exception as Error:
        cursor.execute("ROLLBACK;")
        return{
            'error': str(Error),
            'status': status.HTTP_400_BAD_REQUEST
        }


@app.get("/service/all/free")
def get_all_free_service_for_suborg(id:int):
    try:
        cursor.execute(f'''BEGIN TRANSACTION;
                       SELECT "id",(Select "name" from public."Service" where "id" = "id_service") as name,
                       "date_start",
                       WHERE (Select "id_suborg" from public."Service" where "id" = "id_service") = {id} and "id_user_resp" is NULL;''')
        result = cursor.fetchall()
        json_service_list = []
        for service in result:
            service_json = {
                "id":int,
                "name":str,
                "date_start":str,
            }
            service_json["id"]=service[0]
            service_json["name"] = service[1]
            service_json["date_start"] = service[2]
            json_service_list.append(service_json)
        return json_service_list
    except Exception as Error:
        cursor.execute("ROLLBACK;")
        return{
            'error': str(Error),
            'status': status.HTTP_400_BAD_REQUEST
        }
    
@app.get("/status/all")
def get_all_status():
    try:
        cursor.execute(f'''BEGIN TRANSACTION;
                       SELECT "id","status" from public."Status";''')
        result = cursor.fetchall()
        json_status_list = []
        for status_ in result:
            status_json = {
                "id":status_[0],
                "status":status_[1],
            }
            json_status_list.append(status_json)
        return json_status_list
    except Exception as Error:
        cursor.execute("ROLLBACK;")
        return{
            'error': str(Error),
            'status': status.HTTP_400_BAD_REQUEST
        }
    

@app.get("/user/info")
def get_all_status(login:str):
    try:
        cursor.execute(f'''BEGIN TRANSACTION;
                       SELECT "id","fio",(select "role" from public."Role" where "id" = "id_role")as role,"id_suborg" from public."User"
                       WHERE "ulogin" = '{login}';''')
        result = cursor.fetchone()
        user_json = {
            "id":result[0],
            "fio":result[1],
            "role":result[2],
            "id_suborg":result[3]
        }
        return user_json
    except Exception as Error:
        cursor.execute("ROLLBACK;")
        return{
            'error': str(Error),
            'status': status.HTTP_400_BAD_REQUEST
        }

    
@app.get("/user/all")
def get_all_status():
    try:
        cursor.execute(f'''BEGIN TRANSACTION;
                       SELECT "id","fio" from public."User";''')
        result = cursor.fetchall()
        json_user_list = []
        for user in result:
            user_json = {
                "id":user[0],
                "fio":user[1]
            }
            json_user_list.append(user_json)
        return json_user_list
    except Exception as Error:
        cursor.execute("ROLLBACK;")
        return{
            'error': str(Error),
            'status': status.HTTP_400_BAD_REQUEST
        }



@app.post("/analitic/get/count")
def get_analitics_from(analitic_config:analitic_config):
    field = analitic_config.field
    if (int(field["suborg"]) == -1):
        del field["suborg"]
        analitic_config.keys.remove("suborg")
    key_score = len(analitic_config.keys)
    if (key_score!=0):
        query = f'''BEGIN TRANSACTION;
                SELECT COUNT(*) from public."Services"
                WHERE '''
    else:
        query = f'''BEGIN TRANSACTION;
                SELECT COUNT(*) from public."Services";'''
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
        return result[0]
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
    key_score = len(analitic_config.keys)
    if (key_score != 0):
        query = f'''BEGIN TRANSACTION;
                SELECT id, (SELECT "name" from public."Service" where "id"="id_service") as name,
                (SELECT "status" from public."Status" where "id" = "id_status") as status,
                (SELECT "fio" from public."User" where "id" = "id_user_resp") as resp,
                (SELECT "fio" from public."User" where "id" = "id_user_cust") as cust,
                date_start, date_end, comment
                from public."Services"
                WHERE '''
    else:
        query = f'''BEGIN TRANSACTION;
                SELECT id, (SELECT "name" from public."Service" where "id"="id_service") as name,
                (SELECT "status" from public."Status" where "id" = "id_status") as status,
                (SELECT "fio" from public."User" where "id" = "id_user_resp") as resp,
                (SELECT "fio" from public."User" where "id" = "id_user_cust") as cust,
                date_start, date_end, comment
                from public."Services";'''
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
                continue
            else:
                if (key != "suborg" and is_suborg_insert):
                    query += f"{key} = {field[key]} AND "  
        try:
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