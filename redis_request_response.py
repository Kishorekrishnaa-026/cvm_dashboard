from pydantic import BaseModel, HttpUrl, Field, field_validator,ValidationError
from typing import Optional, List,Union
import json

""" REQUEST PAYLOAD VALIDATION """
# ===============================================================

class RedisRequestData(BaseModel):
    # isUser: int
    messageId: str
    type: str
    message: str
    sentAt: Union[str, int]
    to : str
    sessionId: Union[str, int]
    # roleName:str
    # domainType : int
    # companyId: int
    # userid: int
    # session_name: str
    # chatId: Union[int,None]
    # chatType: str
    # dashBoardUrl: str
    selectedDashImgUrl: str
    # uploadFileUrl : str
    # chatCategoryType :str
    # table: list
    
    # @field_validator("isUser",check_fields=False)
    # @classmethod
    # def isUser_validate(cls,value):
    #     return value
    @field_validator("message",check_fields=False)
    @classmethod
    def message_validate(cls,value):
        return value
    @field_validator("messageID",check_fields=False)
    @classmethod
    def messageID_validate(cls,value):
        return value
    @field_validator("type",check_fields=False)
    @classmethod
    def type_validate(cls,value):
        return value
    @field_validator("sentAt",check_fields=False)
    @classmethod
    def sentAt_validate(cls,value):
        return value
    @field_validator("to",check_fields=False)
    @classmethod
    def to_validate(cls,value):
        return value
    @field_validator("sessionId",check_fields=False)
    @classmethod
    def sessionId_validate(cls,value):
        return value
    # @field_validator("roleName",check_fields=False)
    # @classmethod
    # def roleName_validate(cls,value):
    #     return value
    # @field_validator("domainType",check_fields=False)
    # @classmethod
    # def domainType_validate(cls,value):
    #     return value
    # @field_validator("companyId",check_fields=False)
    # @classmethod
    # def companyId_validate(cls,value):
    #     return value
    # @field_validator("userid",check_fields=False)
    # @classmethod
    # def userid_validate(cls,value):
    #     return value
    # @field_validator("session_name",check_fields=False)
    # @classmethod
    # def session_name_validate(cls,value):
    #     return value
    # @field_validator("chatId",check_fields=False)
    # @classmethod
    # def chatId_validate(cls,value):
    #     return value
    # @field_validator("chatType",check_fields=False)
    # @classmethod
    # def chatType_validate(cls,value):
    #     return value
    # @field_validator("dashBoardUrl",check_fields=False)
    # @classmethod
    # def dashBoardUrl_validate(cls,value):
    #     return value
    @field_validator("selectedDashImgUrl",check_fields=False)
    @classmethod
    def selectedDashImgUrl_validate(cls,value):
        return value
    # @field_validator("uploadFileUrl",check_fields=False)
    # @classmethod
    # def uploadFileUrl_validate(cls,value):
    #     return value
    # @field_validator("chatCategoryType",check_fields=False)
    # @classmethod
    # def chatCategoryType_validate(cls,value):
    #     return value
    # @field_validator("table",check_fields=False)
    # @classmethod
    # def table_validate(cls,value):
    #     return value
    

def get_validated_payload(payload):
    print("get validated payload====>",payload)
    payload = RedisRequestData(**payload).__dict__
    print("after payload",payload)
    # payload["from"] = payload.pop("from_")
    return payload


""" RESPONSE PAYLOAD VALIDATION """

class RedisResponseData(BaseModel):
    # intent: str
    sessionId: str
    # ChatHistoryId: str
    # messageId: str
    response: List[str]
    to: str
    userid: int
    session_name: str


def get_validated_response(response_data):
    return RedisResponseData(**response_data).__dict__

""" ERROR RESPONSE """

def get_code_error_response(data:RedisRequestData):
    # response = {'intent': '',
    #             'sessionId': data["sessionId"], 
    #             'ChatHistoryId': data["ChatHistoryId"], 
    #             'response': 'Something went wrong!', 
    #             'to': data["to"], 
    #             'emotion': ''}
    response = {
            'sessionId': data.sessionId, 
            'response': ["I'm sorry for the inconvenience,Something went wrong in API.Please try again!"], 
            'to': str(data.to),
            'userid':data.userid,
            'session_name':data.session_name,
            }
    return response

def get_validation_error_response(data:RedisRequestData):
    # response = {'intent': '',
    #             'sessionId': data["sessionId"], 
    #             'ChatHistoryId': data["ChatHistoryId"], 
    #             'response': 'Something went wrong!', 
    #             'to': data["to"], 
    #             'emotion': ''}
    response = {
            'sessionId': data.sessionId, 
            'response': ["I'm sorry for the inconvenience,Something went wrong in validation.Please try again!"], 
            'to': str(data.to),
            'userid':data.userid,
            'session_name':data.session_name,
           
            }
    return response

def get_validation_error_response1(data):
    # response = {'intent': '',
    #             'sessionId': data["sessionId"], 
    #             'ChatHistoryId': data["ChatHistoryId"], 
    #             'response': 'Something went wrong!', 
    #             'to': data["to"], 
    #             'emotion': ''}
    response = {          
            'response': ["I'm sorry for the inconvenience,Something went wrong in validation.Please try again!"], 
            }
    return response


""" TESTING """



# ============================================================================

# json_data = {
#     "messageID": "f8d3ceae-1b7b-46f3-8dbe-fe44d94ebc6f",
#     "from": "1731564160696",
#     "to": "16464_200",
#     "sessionId": "1731564160696",
#     "message": "{\"type\":\"text\",\"data\":\"How do i reach you?\",\"link\":\"\"}",
#     "sendAt": 1731564287233,
#     "messageType": "Text",
#     "pdfurl": "",
#     "fileType": "",
#     "isBot": False,
#     "isCustomer": True,
#     "sender": "",
#     "isLike": 0,
#     "type": "assist",
#     "assistType": "Template",
#     "websiteId": "c554fe4b-7e01-4cbb-9f3b-4daeea81b8d8",
#     "domainId": 16464,
#     "isLiveagent": True,
#     "direction": "IN",
#     "ChatHistoryId": "106971",
#     "ChatDurationHistoryId": 135934,
#     "socketId": "1731564160696",
#     "supervisorList": ["16464_200"],
#     "agentIntro": False
# }


# data = {
#     "intent": "Final_intent_intent",
#     "sessionId": "sender_id",
#     "ChatHistoryId": "ChatHistoryId",
#     "response": "Final_response",
#     "to": "user_id",
#     "emotion": None
# }


# print(get_validated_payload(json_data))

# try:
#     payload = get_validated_response(data)

#     print(payload)

# except ValidationError as e:
#     print(e.errors())
