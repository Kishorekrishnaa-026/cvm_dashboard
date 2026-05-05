

import requests
from groq import Groq
from together import Together,Client
from logger import logger

class GroqLlamaVision:

    def __init__(self,api_key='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',model = "meta-llama/llama-4-scout-17b-16e-instruct"):
        self.client = Groq(api_key=api_key)
        self.params = {
            "model": model,
            "temperature": 0.7,
            "top_p": 0.8,
            "max_tokens": 4096,
            "stop": ["<|eot_id|>"],
            "stream": False
        }

    def run(self,prompt,image,stop_words = None) -> str:
        try:
            if stop_words:
                self.params["stop"].extend(stop_words)

            chat_completion = self.client.chat.completions.create(
                messages=[
        {
            "role": "user",
            "content": [
                        {
                            "type": "text",
                            "text": prompt
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": image
                            }
                        }
                    ]
                }
            ],
                **self.params
            )

            response = chat_completion.choices[0].message.content
            return response
        except Exception as e:
            logger.error(f"An error occurred in VISION GROQ: {e}")
            return "Something went wrong in groq"



class TogetherLLM:
    
    def __init__(self,api_key="0427abc1e94a8c9e370665c1850c62ced853458ebfdb1059db88c45be72376f4",model="arcee-ai/virtuoso-large"):
        self.model=model
        self.client = Client(api_key=api_key)
        self.sampling_params = {
            "model":self.model,
            "temperature" : 0.1,
            "top_p" : 0.5,
            "stop" : ["<|eot_id|>"], #'[INST]','[/INST]'
            "max_tokens" : 8096,
        }
        # self.getDescriptionPrompt = "You are a UX/UI designer. Describe the attached screenshot or UI mockup in detail. I will feed in the output you give me to a coding model that will attempt to recreate this mockup, so please think step by step and describe the UI in detail. Pay close attention to background color, text color, font size, font family, padding, margin, border, etc. Match the colors and sizes exactly. Make sure to mention every part of the screenshot including any headers, footers, etc. Use the exact text from the screenshot."
    def run_standalone(self,prompt,stop_words = None) ->str:
        try:
            params = {
                "model":self.model,
                "temperature": 0.1,
                "top_p": 0.7,
                "max_tokens": 100,
                "stop": ["<|eot_id|>"],
                "stream": False
              }
        
            if stop_words:
                self.params["stop"].extend(stop_words)

            chat_completion = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": prompt},
                ],
                **params
            )

            response = chat_completion.choices[0].message.content
            return response
        except Exception as e:
            print("Error occured in standlone Together.AI")
            raise e

    def run(self,query,prompt)-> str:
        try:
            response = self.client.chat.completions.create(
            messages=[{"role": "system", "content": prompt},{"role": "user", "content": query}],
            ** self.sampling_params
            )

            return response.choices[0].message.content
        
        except Exception as e:
            print(f"An error occurred in TOGETHER.AI: {e}")
            raise e

class GroqLLM:

    def __init__(self,api_key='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',model = "llama-3.3-70b-versatile"):

        self.model=model
        self.client = Groq(api_key=api_key)
        self.params = {
            "model": model,
            "temperature": 0.1,
            "top_p": 0.5,
            "max_tokens": 8096,
            "stop": ["<|eot_id|>"],
            "stream": False
        }

    def run_standalone(self,prompt,stop_words = None) ->str:
        try:
            params = {
                "model": self.model,
                "temperature": 0.1,
                "top_p": 0.7,
                "max_tokens": 8096,
                "stop": ["<|eot_id|>"],
                "stream": False
              }
        
            if stop_words:
                self.params["stop"].extend(stop_words)

            chat_completion = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": prompt},
                ],
                **params
            )

            response = chat_completion.choices[0].message.content
            return response
        except Exception as e:
            print("Error occured in standlone Groq")
            raise e

    def run(self,query,prompt,stop_words = None) -> str:
        try:
            if stop_words:
                self.params["stop"].extend(stop_words)

            chat_completion = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": prompt},{"role": "user", "content": query}
                ],
                **self.params
            )

            response = chat_completion.choices[0].message.content
            return response
        except Exception as e:
            print("Error occured in Groq",str(e))
            raise e
        
class GroqLLM_dashboard:

    def __init__(self,model = "meta-llama/llama-4-maverick-17b-128e-instruct"):
        self.client = Groq(api_key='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')
        self.params = {
            "model": model,
            "temperature": 0.7,
            "top_p": 0.85,
            "max_tokens": 4096,
            "stop": ["<|eot_id|>"],
            "stream": False
        }

    def run(self,query,prompt,stop_words = None) -> str:
        try:
            if stop_words:
                self.params["stop"].extend(stop_words)

            chat_completion = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": prompt},{"role": "user", "content": query}
                ],
                **self.params
            )

            response = chat_completion.choices[0].message.content
            return response
        except Exception as e:
            logger.error(f"An error occurred in GROQ: {e}")
            raise e
        
class GroqLLMCheck:

    def __init__(self,model = "deepseek-r1-distill-llama-70b-specdec"):
        self.client = Groq(api_key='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')
        self.params = {
            "model": model,
            "temperature": 0.7,
            "top_p": 0.85,
            "max_tokens": 4096,
            "stop": ["<|eot_id|>"],
            "stream": False
        }

    def run(self,query,prompt,stop_words = None) -> str:
        try:
            
            if stop_words:
                self.params["stop"].extend(stop_words)

            chat_completion = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": prompt},{"role": "user", "content": query}
                ],
                **self.params
            )

            response = chat_completion.choices[0].message.content
            return response
        except Exception as e:
            raise e

class LlamaVision:

    def __init__(self,api_key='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',model = "meta-llama/llama-4-maverick-17b-128e-instruct"):
        self.client = Groq(api_key=api_key)
        self.params = {
            "model": model,
            "temperature": 0.7,
            "top_p": 0.8,
            "max_tokens": 4096,
            "stop": ["<|eot_id|>"],
            "stream": False
        }

    def run(self,prompt,image,stop_words = None) -> str:
        try:
            if stop_words:
                self.params["stop"].extend(stop_words)

            chat_completion = self.client.chat.completions.create(
                messages=[
        {
            "role": "user",
            "content": [
                        {
                            "type": "text",
                            "text": prompt
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": image
                            }
                        }
                    ]
                }
            ],
                **self.params
            )

            response = chat_completion.choices[0].message.content
            return response
        except Exception as e:
            logger.error(f"An error occurred in VISION GROQ: {e}")
            return "Something went wrong in groq"

class TogetherVision:
    
    def __init__(self,api_key="0427abc1e94a8c9e370665c1850c62ced853458ebfdb1059db88c45be72376f4"):

        self.client = Client(api_key=api_key)
        # self.getDescriptionPrompt = "You are a UX/UI designer. Describe the attached screenshot or UI mockup in detail. I will feed in the output you give me to a coding model that will attempt to recreate this mockup, so please think step by step and describe the UI in detail. Pay close attention to background color, text color, font size, font family, padding, margin, border, etc. Match the colors and sizes exactly. Make sure to mention every part of the screenshot including any headers, footers, etc. Use the exact text from the screenshot."
        self.params = {
            "model": "meta-llama/Llama-3.2-90B-Vision-Instruct-Turbo",
            "temperature": 0.2,
            "top_p": 0.8,
            "max_tokens": 4096,
            "stop": ["<|eot_id|>"],
            "stream": False
        }

    def run(self,prompt,imageUrl)-> str:
        try:
            response = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": imageUrl,
                                },
                            },
                        ],
                    }
                ],
                **self.params
            )

            return response.choices[0].message.content
        
        except Exception as e:
            logger.error(f"An error occurred in TOGETHER.AI: {e}")
            raise e
################################################test###############################
# template = """You are a helpful assistant who analyses the dashboard.
# Answer the user query based on dashboard in conversational way and give some insights.

# User: explain the chart
# Assistant: """

# image = "https://qaurstorage.worktual.co.uk/wsnlp/age_distribution.png"

# query = "explain what you observe"
# prompt = template.format(query=query)
# res = llm.run(prompt,image)
# print(res)
######################################################################################

import base64


class TogetherImage:
    def __init__(self):
        self.client = Client(api_key="0427abc1e94a8c9e370665c1850c62ced853458ebfdb1059db88c45be72376f4")

    def encode_image(self,image_path):
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode('utf-8')

    def run(self,getDescriptionPrompt,imagePath):
        try:
            base64_image = self.encode_image(imagePath)

            response = self.client.chat.completions.create(
                model="arcee_ai/arcee-spotlight",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": getDescriptionPrompt},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{base64_image}"
                                },
                            },
                        ],
                    }
                ],
                
            )
            
            # print(response.choices[0].message.content)
            return response.choices[0].message.content
        
        except FileNotFoundError:
            print(f"Error: Could not find image file at {imagePath}")
        except Exception as e:
            print(f"An error occurred: {str(e)}")

