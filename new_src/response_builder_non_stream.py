from abc import ABC, abstractmethod
from redis_request_response import RedisResponseData, RedisRequestData
# from src.post_requests import get_rulebased_bot_data,hit_vllm_model_with_stream
import random
from time import sleep
# from src.prompt import *
import asyncio
# from src.post_requests import get_translated_text
from logger import logger

def post_process(response):
    return response.replace("They","We").replace("they","we").replace("themself","ourself").replace("Themself","Ourself").replace('My','Our').replace("their","our").replace("Their","Our").replace("Assistant:","").replace("Assistant :","").replace('Hi there!','').replace("Hello!","").replace("Thank you for your question.","")


async def async_genrate_streaming_response(response):
    response = response.split()
    temp_res = ""
    for res in response:
        temp_res += res + " "
        await asyncio.sleep(0.05)
        yield temp_res

def sync_genrate_streaming_response(response):
    response = response.split()
    temp_res = ""
    for res in response:
        temp_res += res + " "
        sleep(0.05)
        yield temp_res

class ResponseBuilder(ABC):
    @abstractmethod
    def build_response(self):
        pass



class CannotHandleResponseBuilderNonStream(ResponseBuilder):
    def __init__(self) -> None:
        super().__init__()
        self.rand_ans = [" Sorry, I can't provide a relevant answer at the moment. If you have another question or need assistance with something else, feel free to ask. Thank you!"," Apologies, I can't generate a response for that right now. Feel free to ask another question or explore a different topic."," I'm currently unable to provide an answer to that. If you have a different question in mind, go ahead and ask!"," Sorry, I can't generate a response for your question. If you have another topic or question in mind, feel free to let me know."," I can't address that question at the moment. If there's something else on your mind or another topic you're interested in, feel free to ask."," Unfortunately, I can't provide the information you're looking for right now. If you have another question or a different topic in mind, please share!"," I'm sorry, but I can't offer a response to that inquiry. If there's another question or topic you'd like to explore, feel free to bring it up."]

    def build_response(self,request:RedisRequestData,response,html):
        final_answer = random.choice(self.rand_ans)
        
        final_response = final_answer
        response_dict = {
                    'response':[final_response],
                    'to': str(request.to),
                    'sessionId':request.sessionId,
                    'images':html,

                    }
        return response_dict

class FullResponseBuilderNonStream(ResponseBuilder):
    def build_response(self,request:RedisRequestData,response,html):
        try:
            final_response = [res.replace("abcxyz","Business Intelligence Platform").replace("context","data") for res in response]

            if len(final_response)==1:
                response_dict = {
                            'response':final_response,
                            'to': str(request.to),
                            'sessionId':request.sessionId,
                            'images':html,
                            }
            else:
                response_dict = {
                            'response':final_response,
                            'to': str(request.to),
                            'sessionId':request.sessionId,
                            'images':html,
                            
                            }
            return response_dict
        except Exception as e:
            logger.error(f"Error FullResponseBuilderNonStream {e}")
            raise e

