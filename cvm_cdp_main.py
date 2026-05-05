import requests
import json
import traceback
import redis
import asyncio
import logging
import time
# import pickle
# import os
import concurrent.futures
from pydantic import ValidationError
# import faiss
from new_src.memory import Memory_Buffer,update_history,create_user_memory,get_history
from consumer_group import create_consumer_group
from redis_config import *
from redis_request_response import get_validated_payload,get_validation_error_response,get_validation_error_response1,get_code_error_response,RedisRequestData
from new_src.response_generator import DashboardResponseGeneratorNonStream
from logger import logger
import os
from datetime import datetime



def get_redis_client(RUN_MODE_LOCAL):
    print("into get redis")
    if RUN_MODE_LOCAL==False:
        print("In local redis")
        rc = redis.Redis(host='10.150.0.124', port=6379, db=0,decode_responses=True,password='venchat23423sdnj124')
        # rc = redis.Redis(host='46.43.144.229', port=6379, db=0,decode_responses=True,password='venchat23423sdnj124')

        create_consumer_group(rc, stream_name=REQUEST_CHANNEL, group_name=REQUEST_GROUP_NAME)
    
    else:
        print("In live redis")
        rc = redis.Redis(host='10.150.0.103', port=6379, db=0,decode_responses=True,password='venchat23423sdnj103')

        create_consumer_group(rc, stream_name=REQUEST_CHANNEL, group_name=REQUEST_GROUP_NAME)
        
    print("consumer created")

    return rc


async def send_data_to_redis(rc, data, stream,msg_id):
    # await asyncio.sleep(0.05)
    print("sending data ....",data)
    x=rc.xadd(RESPONSE_CHANNEL,{"message":json.dumps(data)})
    print("XADD-DATA----ID",x)
    rc.xack(stream, REQUEST_GROUP_NAME, msg_id)
    print(f"Data added successfully in stream {stream} ")
    print(f"Acknowledged{msg_id} in this stream {stream} ")
    c=rc.xtrim(stream, maxlen=100)
    stream_length_after = rc.xlen(stream)
    print("Stream length after trimming:", stream_length_after,f"\n\n\n{100*'='}")
    return

def send_data_to_redis_sync(rc, data, stream,msg_id):
    logger.info(f"sending data ....{data}")
    x=rc.xadd(RESPONSE_CHANNEL,{"message":json.dumps(data)})
    print("XADD-DATA----ID",x)
    rc.xack(stream, REQUEST_GROUP_NAME, msg_id)
    print(f"Data added successfully in stream {stream} ")
    print(f"Acknowledged{msg_id} in this{stream} ")
    c=rc.xtrim(stream, maxlen=100)
    stream_length_after = rc.xlen(stream)
    print("Stream length after trimming:", stream_length_after,f"\n\n\n{100*'='}")
    return


# # Class of different styles
class style():
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\032[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'
    # Bright versions of the colors
    BRIGHT_BLACK = '\033[90m'
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_WHITE = '\033[97m'

user_memory = Memory_Buffer(5)
    

async def handle_request(data):
        # request:RedisRequestData =data
        request:RedisRequestData =data[0]
        stream = data[1]
        msg_id = data[2]
        print("DATA====>",request)
        print(">>>>>>>>>>>>>>>>>>> data")
        query=request.message
        logger.info(f"Actual Query :{query}")
        create_user_memory(request.sessionId)
        


        dashboard=DashboardResponseGeneratorNonStream()
        final_response_dict=dashboard.handle_request(request=request)
        # return final_response_dict
        send_data_to_redis_sync(rc,data=final_response_dict,stream=stream,msg_id=msg_id)

     

def process_input(data):
    asyncio.run(handle_request(data))



if __name__ == '__main__':
    
    # try:
        print("Getting Redis Client...")
        rc= get_redis_client(RUN_MODE_LOCAL=True)
    
        rc.delete(f"{REQUEST_GROUP_NAME}")
        # rc.delete(f"{REWARD_REQUEST_GROUP_NAME}")
        while True:
            
            messages = rc.xreadgroup(REQUEST_GROUP_NAME, REQUEST_CONSUMER_NAME, {REQUEST_CHANNEL:'>'})
            # reward= rc.xreadgroup(REWARD_REQUEST_GROUP_NAME, REWARD_REQUEST_CONSUMER_NAME, {REWARD_REQUEST_CHANNEL:'>'})
            # print(">>>>reward",reward)
            for stream, message in messages:
                for msg_id, data in message:
                    print(f"Received message {msg_id} from stream ---{stream}----: {data}")

                    stream_length_before = rc.xlen(REQUEST_CHANNEL)
                    print("Stream length before trimming:", stream_length_before)
                    with concurrent.futures.ThreadPoolExecutor() as executor:
                        print("==============>",type(data["message"]))
                        final_data = json.loads(data["message"])
                    
                        # if "selectedDashImgUrl" not in list(final_data.keys()):
                        #     final_data["selectedDashImgUrl"]=""
                        # if "uploadFileUrl" not in list(final_data.keys()):
                        #     final_data["uploadFileUrl"]=""
                        # if "chatCategoryType" not in list(final_data.keys()):
                        #     final_data["chatCategoryType"]=""
                        # if "domainType" not in list(final_data.keys()):
                        #     final_data["domainType"]=2
                            
                        for key in ["messageId", "type", "message", "sentAt", "to", "sessionId","selectedDashImgUrl"]:
                            if key not in list(final_data.keys()):
                                print(f"\n\n\n!VALIDATION ERROR!:\n missing key :{key}\n")
                                error_response = get_validation_error_response1(final_data)
                                error_response.update({"error_message":"validation failed."})
                                send_data_to_redis_sync(rc, error_response, stream, msg_id)
                                break
                                
                        else:
                            try:
                                print("In VALIDATION",final_data)
                                final_data = RedisRequestData(**final_data)
                                print("after VALIDATION final data")
                            except ValidationError as e:
                                try:
                                    print(f"\n\n\nVALIDATION ERROR:\n\n{e}")
                                    error_response = get_validation_error_response(final_data)
                                    error_response.update({"error_message":str(e)})
                                    send_data_to_redis_sync(rc, error_response, stream, msg_id)
                                    continue
                                except:
                                    print("!VALIDATION! Exception failed to handle")
                                    continue
        
                            try:
                                future = executor.submit(process_input,(final_data,stream,msg_id))
                                result = future.result()
                            except Exception as e:
                                try:
                                    error_response = get_code_error_response(final_data)
                                    with open("error_log.txt", "a") as log_file:  # Open the file safely
                                        log_file.write(f"RESPONSE GENERATION ERROR:\n\n{e}\n")

                                    print(f"\n\n\nRESPONSE GENERATION ERROR:\n\n")
                                    print("\n\nTRACEBACK OF GENERATION ERROR:\n\n",traceback.format_exc())
                                    send_data_to_redis_sync(rc, error_response, stream, msg_id)
                                    continue
                                except:
                                    print("!RESPONSE GENERATION ERROR! Exception failed to handle")
                                    continue

    # except Exception as e:
    #     print("In exception")
    #     print(e)


# if __name__ == '__main__':
    
#     try:
#         print("Getting Redis Client...")
#         while True:            
#             query=input("Enter your query: ")
#             # final_data={'isUser': 1,'messageId': '27efa3e2-b3ec-4f9a-8df4-4b0032e2ecb3',"type":"",'message': query, 'sentAt': 1733371795711, 'to': '1733123384181', 'sessionId': '1733123384181',"roleName":"manager",'companyId': company_id,"userid":8,"session_name":"","chatId":8,"chatType":types[chattype],"dashBoardUrl":"","selectedDashImgUrl":"",'uploadFileUrl': 'https://ccaas-storage.worktual.co.uk/chat/employees_skills_dec5.pdf' }#https://ccaas-storage.worktual.co.uk/chat/8a6dc1da-d452-4bb9-bca9-efa1ed366b91screenshot.png
#             # final_data= {"isUser":1,"messageId":"a7730d01-8000-4000-a64b-a52ddfa2b162","type":"text","message":query,"sentAt":1745995271656,"to":"1742448558379","sessionId":"1745934295163"}
#             final_data= {"isUser":1,"messageId":"a7730d01-8000-4000-a64b-a52ddfa2b162","type":"text","message":query,"sentAt":1745995271656,"to":"1742448558379","sessionId":"1745934295163","roleName":"Team Member","companyId":2,"userid":8,"departmentId":0,"session_name":"one agreement termin","chatId":1698,"chatType":"","dashBoardUrl":"","uploadFileUrl":"","uploadFileType":"null","fileAccessType":"You Only","chatCategoryType":"Legal Team","domainType":2,"selectedDashImgUrl":""}

#             final_data = RedisRequestData(**final_data)
#             res=handle_request(final_data)
#             print(len(res["response"]))
#             if len(res["response"])==1:
#                 response=res["response"][0]
#                 print("++++++++++++++\nResult :\n+++++++++++++\n"+style.BRIGHT_GREEN+f'{response}'+style.RESET)
#             else:
#                 for n,response in enumerate(res["response"]):
#                     print(f"++++++++++++++\nResult {n+1}:\n+++++++++++++\n"+style.BRIGHT_GREEN+f'{response}'+style.RESET)
#     except Exception as e:
#         print("In exception....")
#         print(e) 




# if __name__ == '__main__':
    
#     try:
#         print("Getting Redis Client...")
#         while True:
#             query=input("Enter your query: ")
#             data={'isUser': 1, 'messageId': '27efa3e2-b3ec-4f9a-8df4-4b0032e2ecb3', 'type': 'text', 'message': query, 'sentAt': 1733371795711, 'to': '1733123384181', 'sessionId': '1733123384181'}
#             res=handle_request(data)
#             print(len(res["response"]))
#             if len(res["response"])==1:
#                 print("++++++++++++++\nResult :\n+++++++++++++\n"+style.BRIGHT_GREEN+f'{res["response"][0]}'+style.RESET)
#             else:
#                 for n,response in enumerate(res["response"]):
#                     print(f"++++++++++++++\nResult {n+1}:\n+++++++++++++\n"+style.BRIGHT_GREEN+f'{response}'+style.RESET)
#     except Exception as e:
#         print("In exception")
#         print(e)




