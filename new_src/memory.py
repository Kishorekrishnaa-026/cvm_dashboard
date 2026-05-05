
from typing import List,Dict,Union
from typing import TypedDict



class Conversation(TypedDict):
    User: str
    Assistant: str



class Memory():
    def __init__(self, user_name="User : ",ai_name = "Assistant : "):
        self.memory:List[Dict] = []
        self.user_name = user_name
        self.ai_name = ai_name

    def append_conversation(self,conversation:Conversation):
        self.memory.append(conversation)

    def clear_memory(self):
        self.memory = []

    # def memory_as_string(self):
    #     response_string = ''
    #     if len(self.memory) == 0:
    #         return response_string
    #     for conversation in self.memory:
    #         response_string = response_string +  "\n" + self.user_name + conversation["User"] + "\n"  + self.ai_name + conversation["Assistant"] 
    #     return response_string

    def memory_as_string(self,num_conv:Union[int,None]=None):
        if num_conv == None or num_conv > len(self.memory) or num_conv <= 0:
            num_conv = len(self.memory)
        response_string = ''
        if len(self.memory) == 0:
            return response_string
        for conversation in self.memory[-num_conv:]:
            response_string = response_string +  "\n" + self.user_name + conversation["User"] + "\n"  + self.ai_name + conversation["Assistant"] 
        return response_string


class Memory_Buffer(Memory):
    def __init__(self, buffer_size:int,**kwargs):
        super().__init__(**kwargs)
        self.buffer_size = buffer_size

    def append_conversation(self, conversation: Conversation):
        
        print(f"len of memory {len(self.memory)}")
        
        if len(self.memory) == self.buffer_size:
            self.memory.pop(0)
        return super().append_conversation(conversation)
    
def get_memory(buffer_size:int=5):
    memory =  Memory_Buffer(buffer_size=buffer_size)
    return memory


class Memorydict:
    memory_dict={}

def create_user_memory(session_id):
    if session_id not in Memorydict.memory_dict:
        Memorydict.memory_dict[session_id] = Memory_Buffer(buffer_size=100)
        return f"created successfully session id is {session_id}"
        
def get_user_memory(session_id):
    return Memorydict.memory_dict[session_id]

def update_history(session_id,user_input,bot_response):
    user_memory = get_user_memory(session_id)
    return user_memory.append_conversation({"User": user_input,"Assistant": bot_response})

def get_history(session_id,num_conv ):
    user_memory = get_user_memory(session_id)
    return user_memory.memory_as_string(num_conv =num_conv)




class MemorydictCount:
    memory_dict = {}
    
    print(f"memory_dict {memory_dict}")

def get_count(session_id, imgurl):
    if session_id not in MemorydictCount.memory_dict:
        MemorydictCount.memory_dict[session_id] = {}

    if imgurl not in MemorydictCount.memory_dict[session_id]:
        MemorydictCount.memory_dict[session_id][imgurl] = 1  
    else:
        MemorydictCount.memory_dict[session_id][imgurl] += 1 

    return MemorydictCount.memory_dict[session_id][imgurl]



class Memory_else:
    memo_dict={}
    print(memo_dict)
    
def get_else_count(session_id,var):
    if session_id not in Memory_else.memo_dict:
        Memory_else.memo_dict[session_id]={}
    if var not in Memory_else.memo_dict[session_id]:
        Memory_else.memo_dict[session_id][var]=1
    else:
        Memory_else.memo_dict[session_id][var]+=1
        
    return Memory_else.memo_dict[session_id][var]
        
        
        

# if __name__ == '__main__':
#     memory_1 = Memory(user_name="Vaibhav : ",ai_name="Robot : ")
#     memory_2 = Memory_Buffer(buffer_size=2,user_name="Velmurugan : ",ai_name="AI : ")
#     memory_3 = Memory_Buffer(buffer_size=3)
#     memory_4 = Memory()
#     i = 1

#     while True:
#         user_input = input("Type your input here : ")
#         if user_input.lower() == "quit":
#             break
#         response = f"Response from bot for query {i}"
#         memory_1.append_conversation({"User": user_input,"Assistant": response})
#         memory_2.append_conversation({"User": user_input,"Assistant": response})
#         memory_3.append_conversation({"User": user_input,"Assistant": response})
#         memory_4.append_conversation({"User": user_input,"Assistant": response})
#         print("################")
#         print(memory_1.memory_as_string())
#         print(memory_2.memory_as_string())
#         print(memory_3.memory_as_string())
#         print(memory_4.memory_as_string())
#         print("################")
#         i += 1

# if __name__ == '__main__':
#     convo = Conversation(User="hello",Assistant="World!")
#     print(convo['User'], convo["Assistant"])


    








#-----------------------------------------------------------------------------

# from typing import List, Dict, Union, TypedDict



# # In-memory user conversation management
# class Conversation(TypedDict):
#     User: str
#     Assistant: str

# class Memory:
#     def __init__(self, user_name="User : ", ai_name="Assistant : "):
#         self.memory: List[Dict] = []
#         self.user_name = user_name
#         self.ai_name = ai_name

#     def append_conversation(self, conversation: Conversation):
#         self.memory.append(conversation)

#     def clear_memory(self):
#         self.memory = []

#     def memory_as_string(self, num_conv: Union[int, None] = None):
#         if num_conv is None or num_conv > len(self.memory):
#             num_conv = len(self.memory)
#         return "".join([f"\n{self.user_name}{conv['User']}\n{self.ai_name}{conv['Assistant']}" 
#                         for conv in self.memory[-num_conv:]])


