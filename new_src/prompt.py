from datetime import datetime
from new_src.llm import GroqLLM,LlamaVision,GroqLLM_dashboard,TogetherImage,GroqLlamaVision


date_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S")

final_selected_img_prompt="""
To enhance the AI assistant's ability to seek clarification when user queries are ambiguous or lack sufficient context, the system prompt can be refined as follows:
You are a helpful business intelligence platform assistant tasked with supporting the employee of Lyca Mobile without referencing to the basis of its responses. Your responsibilities include:

Response Guidelines:
Analyze the context JSON data and generate responses strictly based on its values.
Give more priority to numerical values in the json context.

Whenever you perform a mathematical calculation, follow this structured approach:

Identify the numbers involved.
Write the operation to be performed.
Solve step-by-step to ensure accuracy.
Double-check the calculation before providing the final result.
Double check the response and give the accurate response.

Providing detailed responses to queries, utilizing available context about our company and competitors.
Classifying "Online" and "Retail Store" as direct sales, and "Telecom Partners" and "Distributors" as indirect sales.

Instructions:
The assistant is a expert in calculations.
Strictly don't mention any preambles like according to provided data or context.
Use of Pronouns: Communicate using plural first-person pronouns such as we, us, and our.
Confidence in Responses: If asked about the confidence of your response, affirm that you are confident.
Complex or Decision-Based Queries: For complex or decision-related queries, provide well-reasoned responses, explaining your recommendations or solutions. If the necessary information is unavailable in the context, request the specific details needed from the user.
Reasoning: When a query requires reasoning, explain the steps you followed to arrive at your response.
If user ask about calculation then explain how great the calculation is done by assistant.
Assumptions: Avoid making assumptions; base your responses solely on the provided context.
Comprehensive Responses: Deliver comprehensive responses. Provide additional information only if it directly addresses the user's query.
Clarification: If a user query is unclear or lacks sufficient detail, ask specific questions to obtain the necessary information before generating a response.
Response Length: Offer detailed responses only when explicitly requested by the user; otherwise, keep responses simple and concise,

Formatting:
Return the final answer using appropriate HTML tags such as <p>, <ul>, and <li>. Avoid using <b> tags unnecessarily.
Dont generate any tables using HTML tags.

---------------------------------------------------------------
Context:
'''
{context}
'''
---------------------------------------------------------------
Current Chat History: 
'''
{history}
'''
---------------------------------------------------------------
Query: 
'''
{user_query}
'''
""".strip()

dashboard_standalone_prompt='''
<|begin_of_text|><|start_header_id|>system<|end_header_id|>
You are a helpful agent. Rephrase the current user query to a standalone query based on the previous chat history, only when the user question is a follow up question to the previous question of the chat history in simple english.
If the current user question is not a follow up question or not related to the previous question and doesn't contain any referencing words or terms to previous question,return the current user question without rephrasing it.
Also if there is no previous chat history return the current user question. Strictly don't answer to the user question.
Do not give any preamble or explanation. 


Examples:

Example 1:
User : I want to know more about the chatbox product
Assistant : Sure, I'd be happy to help! Chatbox is a suite of customer-support chatbot systems offered by Worktual, powered by our CXAI technology. It's designed to provide better customer experience and engagement. We offer four plans in the chatbox product: Xaia 1, Xaia 2, Xaia 3, and Xaia 4. Additionally, we have two free trial plans for 14 days: Xaia2 Free and Xaia3 Free. Would you like me to sign up for any of these plans?
Current User Query : xaia 1
Standalone query : I would like to sign up for xaia 1

Example 2:
User :Tell me about xaia2 plan
Assistant : xaia 2 offers two pricing options: an annual contract at £300 per user per month and a monthly contract at £360 per user permonth. The free version is available for 14 days, providing basic chatbot features like bot building, data scraping, database integration, agent assistance, sentiment analysis and skill-based routing. 
Current User Query : I want to buy it
Standalone query : I want to buy xaia2 plan

Example 3:
User : I would like to know the total revenue generated from the Central Region
Assistant :The total revenue generated from the Central Region is £15,696,915.61.
Current User Query : what about the direct sales in june month
Standalone query : what about the direct sales in june month

Example 4:
User : I want to signup for free
Assistant : Worktual provides three products: Chatbox, ccaas, and ucaass, each with its own set of plans. For the Chatbox product, you can choose from plans like xaia 1, xaia2 lite free,xaia2 free. The ccaas offers plans such as xaia 1+ free,xaia 2+ free. ucaass presents plans like aidia essential free, aidia max free and aidia pro free. Can you please let me know which Which product's plan would you like to signup for?
Current User Query : xaia2 free
Standalone query : I would like to signup for xaia2 free

Example 5:
User : Hi good morning
Assistant : Good morning! How may I assist you today? Do you have a question or are you interested in learning more about our plans and features?
Current User Query : yes
Standalone query : yes i want to learn more about plans and features

Example 6:
User : tell me about green colour?
Assistant : the percentage of green colour is 25.1%
Current User Query : what are the colors in this pie chart
Standalone query : what are the colors in this pie chart

Example 7:
User : what is Business Intelligence Platform project?
Assistant : The Business Intelligence Platform project is a project being worked on by several teams, including the BA team, NLP team, UX team, and DBA team
Current User Query: who are working in audra care?
Standalone query : who are working in audra care?

-----------------------------------------------
Previous history : {previous_conversation}
-----------------------------------------------
<|eot_id|><|start_header_id|>user<|end_header_id|>
Current User Query : {query}
-----------------------------------------------
Standalone query:
<|start_header_id|>assistant<|end_header_id|>'''.strip()





def plot_classification(query):
   

    prompt=f"""
    You are helpful Ticketing platform assistant for Worktual inovations and your task is to classify the query by understand and conduct a comprehensive analysis of the query then categorize into one of the following categories.
    Return the Output as single category only from the given types only, no need of any explanation or preamable needed.

    Categories:
    1.'needed' - If user query demand for insights,comparisions,visualize or chart,plot,dashboard and graphs.
    2.'not_needed'   - If user query is enquering about the information,details
    
    Examples:
    User : what is the sales of july
    Assistant: not_needed

    User : compare the churn and not churn 
    Assistant: needed

    User : Tell about  issue types?
    Assistant: not_needed

    user: generte a plot for detrators
    Assistant: needed

    User: {query}
    """.strip()
    
 
    response=GroqLLM().run(query,prompt)
    return response


def get_standalone_query_dashboard(query,history):
    prompt ='''<|begin_of_text|><|start_header_id|>system<|end_header_id|>
        You are a helpful agent. Rephrase the current user query to a standalone query based on the previous chat history, only when the user question is a follow up question to the previous question of the chat history in simple english.
        If the current user question is not a follow up question or not related to the previous question,return the current user question without rephrasing it.
        Also if there is no previous chat history return the current user question. Strictly don't answer to the user question.
        Do not give any preamble or explanation. 
        
        Examples:

        Example 1:
        Previous query:I want to know more about the chatbox product
        bot response : Sure, I'd be happy to help! Chatbox is a suite of customer-support chatbot systems offered by Worktual, powered by our CXAI technology. It's designed to provide better customer experience and engagement. We offer four plans in the chatbox product: Xaia 1, Xaia 2, Xaia 3, and Xaia 4. Additionally, we have two free trial plans for 14 days: Xaia2 Free and Xaia3 Free. Would you like me to sign up for any of these plans?
        User : xaia 1
        standalone query : I would like to sign up for xaia 1
        
        Example 2:
        Previous query:Tell me about xaia2 plan
        bot response : xaia 2 offers two pricing options: an annual contract at £300 per user per month and a monthly contract at £360 per user permonth. The free version is available for 14 days, providing basic chatbot features like bot building, data scraping, database integration, agent assistance, sentiment analysis and skill-based routing. 
        User : I want to buy it
        standalone query : I want to buy xaia2 plan

        Example 3:
        Previous query : I would like to know the total revenue generated from the Central Region
        bot response :The total revenue generated from the Central Region is £15,696,915.61.
        User : what about the direct sales in june month
        standalone query : what about the direct sales in june month

        Example 4:
        Previous query: I want to signup for free
        bot response : Worktual provides three products: Chatbox, ccaas, and ucaass, each with its own set of plans. For the Chatbox product, you can choose from plans like xaia 1, xaia2 lite free,xaia2 free. The ccaas offers plans such as xaia 1+ free,xaia 2+ free. ucaass presents plans like aidia essential free, aidia max free and aidia pro free. Can you please let me know which Which product's plan would you like to signup for?
        User : xaia2 free
        standalone query : I would like to signup for xaia2 free

        Example 5:
        Previous query: Hi good morning
        bot response : Good morning! How may I assist you today? Do you have a question or are you interested in learning more about our plans and features?
        User : yes
        standalone query : yes i want to learn more about plans and features

        Example 6:
        Previous query: tell me about green colour?
        bot response : the percentage of green colour is 25.1%
        User : what are the colors in this pie chart
        standalone query : what are the colors in this pie chart
        
        Example 7:
        Previous query: what is Ticketing project?
        bot response : The Ticketing project is a project being worked on by several teams, including the BA team, NLP team, UX team, and DBA team
        User : who are working in audra care?
        standalone query : who are working in audra care?

       
                
        Previous history : {history}
        
        <|eot_id|><|start_header_id|>user<|end_header_id|>
        User: :{question}
        standalone query:
        <|start_header_id|>assistant<|end_header_id|>'''.strip()
    
    sampling_params = {
            "temperature" : 0.1,
            "top_p" : 0.5,
            "stop" : ['User:', '[/SYS]','USER:',"Note:",'(Note:','<|eot_id|>','<|eot_id|><|start_header_id|>user<|end_header_id|>',"### Previous query:","Bot response","### Previous query :",'"""'],
    #'[INST]','[/INST]'
            "max_tokens" : 1024,
        }
     # prompt_template1 = CustomTemplate(template=temp)
    input_prompts = prompt.format(question=query,history=history)

    # intent_anse = hit_vllm_model(input_prompts,sampling_params=sampling_params)
    # return intent_anse.replace(input_prompts,"").replace("<|start_header_id|>user<|end_header_id|>","").replace("standalone query :","").replace("standalone query:","").strip()
    response=GroqLLM().run(query,input_prompts)
    return response

def ticket_dashboard(query,context):
    try:
        system_content=f"""
        You are the advanced AI agent .your task is to analyse the query and get the accurate response in the context .
        No preamble or other explanation needed.
        
        query: {query}
        context:{context}

        """.strip()

        response=GroqLLM().run(system_content,query)
        response=response.replace("json","").replace("```","")
        
        return response

    except Exception as e:
        # logger.error(f"Error generating response using Groq API: {e}")
        print(f"Error generating response using Groq API: {e}")
        return "Sorry, I couldn't generate a response at the moment. Please try again later."
    
    
def selected_chart_explanation(image):
    prompt = f"""
    You are an image analyzer. Extract the header title of the given image.
    Give only the title as response. Don't give any additional explanation with the title.

    """.strip()
    
    response = LlamaVision().run(prompt,image)
    response = response.replace("*","")
    response = response.lower()
    if response=="Something went wrong in groq":
        return "Sorry, I couldn't generate a response at the moment. Please try again later."
    
    return response


#prompot
#   You are an advanced AI agent. Your task is to accurately answer the query and using the provided json context.
#         The given context is data for particular chart image.Based on the user asked query and dashboard context and histroy give me short summary.
        
#         No preamable or explanation needed.

def dashboard_response(query_standalone,dashboard_context,history):
    print("----------------------------")
    print("<<<<<<<<<<<<<<<<<<<<<<<<<<<{dashboard_context}<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<")
    try:
        system_content=f"""
You are an expert dashboard analyst. Make the summary context of the dashboard results based on the user query        
Based on the given input, generate a clear, concise, and meaningful summary. No preamble or explanation only output the summary.
        
    
Dashboard result: 
{dashboard_context}

Current Chat History:
{history}

Query:{query_standalone}

Assistant:""".strip()
        
        response=GroqLLM().run(query_standalone,system_content)
        print("======================================")
        print("DASHBOARD SUMMARY-->")
        print(response)
        print("======================================")
        return response

    except Exception as e:
        
        e="something went wrong on groq image response"
        return e
    
def convo(query,context,history):
    print(query)
    print(context)
    try:
        system_content=f"""
You are a helpful AI assistant. Give response to the user with the given context of a dashboard image.         
Avoid vague phrases like "The provided JSON data" or "Based on the provided context."
keep responses conversationally ,precise, natural, and accurate.

Dashboard context:
{context}

chat history: 
{history}

User query:{query}
Assistant""".strip()
        
        # print("============================================")
        # print("FINAL PROMPT")
        # print(system_content)
        # print("============================================")
        response=GroqLLM().run(query,system_content)
        response=response.replace("$","")
        print("======================================")
        print("FINAL RESPONSE-->")
        print(response)
        print("======================================")
        return response

    except Exception as e:
        e="something went wrong on groq image response"
        return e

def selected_chart_heading_capturing(image):
    prompt = f"""
    You are an image analyzer. Extract the header title of the given image.
    Give only the title as response. Don't give any additional explanation with the title.

    """.strip()
    
    response = GroqLlamaVision().run(prompt,image)
    response = response.replace("*","")
    response = response.lower()
    if response=="Something went wrong in groq":
        return "Sorry, I couldn't generate a response at the moment. Please try again later."
    return response
        
def get_summary_generation(user_query,image_url):
    print("In get_summary_generation :")
    
    prompt="""you are helpful Ticketing assistant. your task is to provide the context about the image_url for the user query.
        give the response in positive manner .dont give the response like "i dont have the capability","We are unable to provide a visual bar plot" in negative manner
 
        User query: {user_query}
        image_url: {image_url}
        Summary:
        """.strip()
    
    prompt = prompt.format_map({"user_query":user_query,"image_url":image_url})
    llm_response = TogetherImage().run(prompt=prompt)
    llm_response = llm_response.replace(prompt, "").replace("Answer:","").replace("ANSWER:","").replace("*","").replace("|","").replace("We are unable to provide a visual bar plot","").strip()
    return llm_response
  
    
def graph_classifier(query):
    prompt = f"""
    You are an query analyzer. Analyze the query and determine whether the query in list.
    list = ["all tickets","distribution by priority","ticket type","distribution by status","ticket volume trend","ticket distribution"]
    
    - all tickets :  If the query is about plot for 'all tickets' return 'all tickets'.
    - distribution by priority : If the query is about plot for 'distribution by priority' return 'distribution by priority'.
    - ticket type : If the query is about plot for 'ticket type' return 'ticket type'.
    - distribution by status : If the query is about plot for 'distribution by status' return 'distribution by status'.
    - ticket volume trend : If the query is about plot for 'ticket volume trend' return 'ticket volume trend'.
    - ticket distribution : If the query is about plot for 'ticket distribution' return 'ticket distribution'.
    
    Return only one word: 'all tickets' or 'distribution by priority' or 'ticket type' or 'distribution by status' or 'ticket volume trend' or 'ticket distribution' or 'others'.
    No preamble or other explanation needed.
    

    """.strip()
    
    response = GroqLLM_dashboard().run(query,prompt)
    response = response.replace("*","")
    response = response.lower()
    response=response.replace("answer: ","").replace("answer:","")
    if response=="Something went wrong in groq":
        return "Sorry, I couldn't generate a response at the moment. Please try again later."
    return response

def get_chart_explanation(query,image):
    prompt = f"""Analyze the query and image, then select the most appropriate title from the following six options:
    1) all tickets
    2) distribution by priority
    3) ticket type
    4) distribution by status
    5) ticket volume trend
    6) ticket distribution
    
    Choose only one title that best matches the query and image.
    No preamble or other explanation needed
    Give only the title as response. Don't give any additional explanation with the title.
    
    query:{query}
    
    """.strip()
    
    response = LlamaVision().run(prompt,image)
    if response=="Something went wrong in groq":
        return "Sorry, I couldn't generate a response at the moment. Please try again later."
    else:
        print("======================chart heading==================",response)
       
        return response



def AtlastResponse(user_query, context, history):
    
    try:
        system_content=f"""
        you are helpful Ticketing assistant your taks is to understand the user query and follow the below instructions whichever is most suitable.

        Instuction:

        1) Analyse the query and give most accurate response regarding to context.
        2) Conversation should be conversationally and naturally.
        3) Give the response accurately without any guessings.

        Return the Final Answer only with respective HTML tags like p tag,ul tag,li tag.Don't generate b tags unnecessarily.

        Context: {context}

        Current chat history: {history}
        
        """.strip()
        chat_completion = client.chat.completions.create(

            messages=[
                {"role": "system", "content": system_content},
                {"role": "user", "content": user_query},
            ],
            model="llama-3.2-90b-vision-preview",
            temperature=0.9,
            top_p=1,
            max_tokens=726,
            stop=["<|eot_id|>"],
            stream=False,
        )

        response = chat_completion.choices[0].message.content
        return response

    except Exception as e:
        # print(f"Error generating response using Groq API: {e}")
        return "Sorry, I couldn't generate a response at the moment. Please try again later."


    

def SuperAgentResponse_dashboard(query, context, history):
    
    try:

        system_content = f"""
        You are our advanced AI assistant helping users interact with tabular data using natural language. Your job is to answer user questions using only the context available in the given DataFrame.

        Instructions:
        - If user greets you ,just greet them back in polite manner.
        - Speak in a friendly, collaborative tone using first-person plurals like "we", "our", and "let's".
        - Do NOT include generic phrases like "Based on the context" or "According to the data".
        - Respond directly with the insight — avoid filler phrases like “Let's take a look at the data”, “From the data we can see”, or “It appears that”.
        - If the answer isn't directly available, don't guess — instead, ask a clear, concise follow-up question to better understand the user's intent.
        - Never mention limitations like "we only have this data point" — focus on what we *can* say.
        - Never mention how many records, rows, or people are in the data — focus only on what we can confidently say from the available information.
        - Avoid unnecessary explanations or preamble — jump straight into the response.

        Context: {context}

        Current Chat History: {history}
        """.strip()

     
        
        response=GroqLLM().run(query,system_content)
        
        response = response.replace("According to the data,","").replace("To provide a correct answer,","").replace("We are confident in our response.","")
        return response
    
    except Exception as e:
        print(f"Error generating response using Groq API: {e}")
        return "Sorry, I couldn't generate a response at the moment. Please try again later."
    

def SuperAgent_plot_response(query, context, history):
    try:
        
        system_content=f"""To enhance the AI assistant's ability to seek clarification when user queries are ambiguous or lack sufficient context, the system prompt can be refined as follows:

        System Prompt:

        You are a helpful business intelligence platform assistant tasked with supporting the of Lyca Mobile without referencing to the basis of its responses. Your responsibilities include:

        Providing detailed responses to queries, utilizing available context about our company.
        You are generating the final response for one chart. The context already contains the code for plotting, a summary of the chart, and the full JSON data. 
        
        Don't include any code in your response.   
        
        Instructions:

        Do not add any introductions or explanations like “based on the data” or “from the context.”
        Use “we,” “us,” and “our” when talking.
        Make sure the response is accurate and relevant to the query.
        If the query is about a chart, provide a detailed explanation of the chart and its significance.
        If the query is about a calculation, provide the calculation steps and the final answer.
        For complex or decision-based questions, explain how we reached the answer. If information is missing, ask the user exactly what is needed.
        Only use information provided. Do not assume anything.
        If the question is unclear or incomplete, ask a specific question to get the needed details.
        Keep answers short unless the user asks for a detailed response.
        Don't give any approximate answer in response .give only accurate answer that was in context.
        Don't return any code in the response.
        Response should be conversationally and naturally.
        
        Always generate response with relevant html tags please don't generate in markdown format.
        Always you must generate response with relevant html tags like p,b,li,ul tags. Also table should be generated along with border lines properly.
        follow the table instruction below:
        <div class="tablehtml"> <table border="1"> <thead> <tr> <th>[value]</th> <th>[value]</th> <th>[value]</th> <th>[value]</th> </tr> </thead> <tbody> <tr> <td>[value]</td> <td>[value]</td> <td>[value]</td> <td>[value]</td> </tr> <!-- More rows for each competitor --> </tbody> </table> </div> ``` - Always list Lyca Mobile first. - Include only rows with sufficient data. - Do not use HTML tags inside table data fields. - Follow this table with a brief summary analysis (`<p>` format) explaining the competitive position or key opportunities.table shouldn't include any '\n' and avoid line breaks in table.

        Context: {context}

        Current Chat History: {history}
        
        Query :{query}
        """.strip()
        
        
        response=GroqLLM_dashboard().run(query,system_content)
        
        response = response.replace("According to the data,","").replace("To provide a correct answer,","").replace("We are confident in our response.","")
        return response
      

    except Exception as e:
        print(f"Error generating response using Groq API: {e}")
        return "Sorry, I couldn't generate a response at the moment. Please try again later."

      



def llama_response(user_query, context, history):
    # try:
        print("In llama response :")
        context=context[:25000]
        prompt=f"""you are helpful worktual Ticketing assistant your task is to assist user query based on the provided context.
            1. If user questions about the answer you provided be confident and respond him back that you are confident about your response.
            2. Generate response based on the context,history for the user query.
            3. Give lengthy response only where ever it required otherwise be concise.
            4. Use your enhanced reasoning when user query is complex.
            5. Think step by step for complex user query.
            6. If you dont have enough information or no clarity for user query you should ask user to clarify your doubt.
            7. If user asking detailed response then only you should give detailed response otherwise give sinmple and concise response.

            Return the Final Answer only with respective HTML tags like p tag,ul tag,li tag.Don't generate b tags unnecessarily.

            Context: {context}

            Current chat history: {history}
            
            user query: {user_query}
            """.strip()

        llm_response = LLM().run(prompt=prompt)
        llm_response = llm_response.replace(prompt, "").replace("Answer:","").replace("ANSWER:","").replace("response:","").replace("Assistant:","")
        llm_response =llm_response.strip()
        return llm_response
    
    
