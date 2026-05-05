import pandas as pd
import pickle
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import re
from logger import logger
# model = SentenceTransformer('all-mpnet-base-v2',device='cpu')
model = SentenceTransformer("all-mpnet-base-v2",device="cpu")#BAAI/bge-m3
#model = model.to('cpu')

def get_pickle(path):
    with open(path,"rb") as f:
        result =pickle.load(f)
    return result


# qn_embeddings = get_pickle('/home/vectone/Desktop/dash_chat/Agent_greeting_question_nov_23_v1.pkl')
# intents = get_pickle('/home/vectone/Desktop/dash_chat/Agent_greeting_intent_nov_23_v1.pkl')
# bot_output = get_pickle('/home/vectone/Desktop/dash_chat/Agent_greeting_answer_nov_23_v1.pkl')


qn_embeddings = get_pickle('/root/xaia3_live/xaia3_streaming_may_24/src/Agent_greeting_question_nov_23_v1.pkl')
intents = get_pickle('/root/xaia3_live/xaia3_streaming_may_24/src/Agent_greeting_intent_nov_23_v1.pkl')
bot_output = get_pickle('/root/xaia3_live/xaia3_streaming_may_24/src/Agent_greeting_answer_nov_23_v1.pkl')

def greetings_data(input_text,domainId,chatId):
    # print("eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee :",input_text)
    logger.info("Checking for the greetings")
    # preprocesing the input data
    req = re.sub(r'[^A-Za-z0-9]', ' ', input_text.lower())
    req = re.sub(r"\s+", ' ', req)

    # Encode the text to get embeddings
    req_embeddings = model.encode([req]).reshape(1, -1)

    # Compute similarity
    cosine_sim = cosine_similarity(qn_embeddings, req_embeddings)
    cosine_sim = [(idx, item) for idx, item in enumerate(cosine_sim)]
    sim_scores = sorted(cosine_sim, key=lambda x: x[1], reverse=True)

    # Return response of the top most similar question
    top_score = sim_scores[0]
    g = top_score[1]
    qn_indice = top_score[0]
    bot_response=bot_output.iloc[qn_indice]
    intent = intents.iloc[qn_indice]
    # g = 0.7
    # bot_response=""
    # intent = "others"
    # if intent == "Live_Agent":
    #     intent="transfer_live_agent"

    return float(g),bot_response,intent


# while True:
#     a= input("user_query : ")
#     b=greetings_data(a)
#     print(b)
# #     print()

