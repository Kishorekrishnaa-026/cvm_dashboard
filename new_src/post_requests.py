import requests
import re
from groq import Groq
from new_src.llm import LLM,GroqLLM
from new_src.prompt import PROMPTS
# from llm import LLM
# from prompt import PROMPTS
import http.client
import json
rand_ans = [" Sorry, I can't provide a relevant answer at the moment. If you have another question or need assistance with something else, feel free to ask. Thank you!"," Apologies, I can't generate a response for that right now. Feel free to ask another question or explore a different topic."," I'm currently unable to provide an answer to that. If you have a different question in mind, go ahead and ask!"," Sorry, I can't generate a response for your question. If you have another topic or question in mind, feel free to let me know."," I can't address that question at the moment. If there's something else on your mind or another topic you're interested in, feel free to ask."," Unfortunately, I can't provide the information you're looking for right now. If you have another question or a different topic in mind, please share!"," I'm sorry, but I can't offer a response to that inquiry. If there's another question or topic you'd like to explore, feel free to bring it up."]
llm=LLM()


def dashboad_endpoint(query,session_id,selectedDashImgUrl):
    try:
        print("In dashboard endpoint data===>>")
        payload={
        "query": query,
        "session_id": session_id,
        "selectedDashImgUrl":selectedDashImgUrl
        }
        response=requests.post("http://46.43.144.145:8002/dashboard_lyca_bip",json=payload)
        response=response.json()

        final_response=response["response"]
        html=response["html"]

        return final_response,html

    except Exception as e:
        print("Error in dashboad_endpoint")
        raise e
