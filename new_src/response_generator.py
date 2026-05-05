import re
import pandas as pd
from new_src.response_builder_non_stream import *
from new_src.greetings import greetings_data
from redis_request_response import *
from abc import ABC, abstractmethod
from new_src.memory import get_history
from new_src.memory import Memory_Buffer,update_history,create_user_memory,get_history,get_else_count,get_count
from logger import logger
from new_src.prompt import final_selected_img_prompt,selected_chart_heading_capturing,get_chart_explanation ,dashboard_standalone_prompt,plot_classification,SuperAgent_plot_response,SuperAgentResponse_dashboard
from new_src.dashboard_formated import dashboard_code_generation,CodeRunner,take_screenshot,text_output_path
from new_src.llm import GroqLLM,TogetherImage,GroqLlamaVision
import sqlite3
import pandas as pd
from bs4 import BeautifulSoup




# Class of different styles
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

class ResponseGenerator(ABC):

    @abstractmethod
    def handle_request(self):
        pass
        

def extract_metadata_1(): 
    
    df = pd.read_csv('/root/cvm_dashboard/2019_2020/UNIFIED_DATA_CVM_METRICS_CHURN_LABELLED_UNIQUE_BUNDLES_JULY_03_6PM_2019_2020.csv')
    
    metadata = {}
    metadata['Number of Columns'] = df.shape[1]
    metadata['Schema'] = df.columns.tolist()
    metadata['Data Types'] = str(df.dtypes)
    metadata['Sample'] = df.head(1).to_dict(orient="records")
    return metadata


def query_generator(user_query):
    try:
        csv_outs  = extract_metadata_1()
        Schema = csv_outs['Schema']
        Sample =csv_outs['Sample']
        Data_type =csv_outs['Data Types']  
        
        prompt=f"""
        You are an expert data analyst.
        Your task is to generate a valid and accurate SQL query based on the user's question.
        Use only the columns listed in the Schema. Infer context and intent from the user query and Sample row, but do not invent any column or table names.

        columns description:
            mobileno: Unique identifier for each customer (mobile number)
            firstname: Customer's first name
            lastname: Customer's last name
            email: Customer's email address
            city: City where the customer residestial
            postcode: Postal code of the customer's location
            countrycode: Country code associated with the customer
            tenure_days: Total number of days the customer has been active
            customerin_date_time: Date and time the customer was first onboarded
            customerout_date_time: Date and time the customer left or became inactive
            topup_count: Total number of top-up transactions
            topup_sum: Total amount spent on top-ups
            topup_mean: Average amount spent per top-up
            topup_max: Maximum single top-up amount
            first_topup_date: Date of the customer's first top-up
            last_topup_date: Date of the customer's most recent top-up
            topup_peak_hour: Most frequent hour of the day when top-ups occur
            avg_topup_interval_days: Average number of days between top-ups
            bundle_count: Total number of bundles purchased
            bundle_sum_spend: Total spend amount on bundles
            bundle_mean_spend: Average spend per bundle
            first_bundle_date: Date of first bundle purchase
            last_bundle_date: Date of last bundle purchase
            first_bundle_id: ID of the first purchased bundle
            last_bundle_id: ID of the last purchased bundle
            favorite_bundle_ids: Most frequently purchased bundle IDs
            bundle_peak_hour: Peak hour for bundle usage
            overall_sentiment_with_count: Total number of support interactions with sentiment measured
            count_complain: Number of complaints raised by the customer
            count_inquiry: Number of inquiries made by the customer
            count_request: Number of support requests raised
            dominant_issue_type: Most frequent type of issue raised by the customer as [complain, inquiry, request, uncontacted]
            total_spend_amount: Total spend including top-ups and bundles
            topup_peak_day_num: Day of the week with the most top-ups (0 = Monday, 6 = Sunday)
            bundle_peak_day_num: Day of the week with the most bundle usage
            avg_bundle_interval_days: Average number of days between bundle purchases
            list_bundles: List of all unique bundle IDs purchased by the customer
            tenure_months: Total number of months the customer has been active
            ARPU_per_days: Average revenue per user per day
            ARPU_per_month: Average revenue per user per month
            CLV_simple: Simple estimate of customer lifetime value
            last_activity_date: Date of the customer's most recent activity
            Recency: Number of days since the customer's last activity
            Frequency: Number of transactions or interactions
            Monetary: Total value of the customer's transactions
            R: Recency score based on ranking
            F: Frequency score based on ranking
            M: Monetary score based on ranking
            RFM_Score: Combined RFM score for customer segmentation
            pos_sent: Count of positive sentiment responses
            neg_sent: Count of negative sentiment responses
            neu_sent: Count of neutral sentiment responses
            nps_score_proxy: individual customers sentimental score.
            nps_category: NPS category label (Promoter, Passive, Detractor)
            arpu_category: ARPU-based customer segment as [High ARPU, Medium ARPU, Low ARPU]
            clv_category: CLV-based customer segment as [High CLV, Medium CLV, Low CLV]
            rfm_category: RFM-based segment label as [At Risk, Big Spender, Champion, Loyal Customer, Others]
            nbo_segment: Segment group for Next Best Offer as [nbo_segment, Churn Risk, General, Low Value, Upsell Target, VIP]
            nba_action: Recommended Next Best Action for the customer
            churn: Churn label (Churn, Not churn)
            unique_bundles: Number of distinct bundle IDs purchased

        
        Context:
            - A DataFrame named 'df' is loaded with CSV data.
            - Treat 'df' as a SQL table.
            - The SQL dialect is standard SQL (use SELECT, WHERE, GROUP BY, etc.).
            - The schema represents actual column names.
            - Sample gives one row of real data to understand values and patterns.
            - Data types describe each column's format.

        Input:
        Schema (column names): {Schema}
        Sample Row (first row from the data): {Sample}
        Data Types: {Data_type}

        Instructions:
        1. Based on the user query, identify relevant columns.
        2. Generate the SQL query only. No explanation, no markdown.
        3. Do not use any column not found in the schema.
        4. Keep column names case-sensitive as per the schema.
        5. If aggregation is asked, use appropriate GROUP BY or aggregation functions.
        6. data has None values also , so dont consider the None.
        
        Guidelines:
            - strftime() instead of EXTRACT()

        Output format :
            - start with ```SELECT```

        User Question:{user_query}

        """

        llm_response = GroqLLM().run(user_query,prompt)
        llm_response = llm_response.replace(prompt, "").replace("Answer:","").replace("ANSWER:","")
        response=llm_response.replace("```python","").replace("```","").replace("df","customer_data")
        return response
    
    except Exception as e:
        print(e)





class DashboardResponseGeneratorNonStream(ResponseGenerator):

    def handle_request(self,request:RedisRequestData):
        # print(">>>>",type(request),request)
        html=[]
        image_explanations=""
        query=request.message
        selectedDashImgUrl = request.selectedDashImgUrl
        print("-----------<type>-----------",type(request.sessionId))
        db_file = '/root/cvm_dashboard/new_src/UNIFIED_DATA.db'

        create_user_memory(request.sessionId)
        current_memory=get_history(session_id=request.sessionId,num_conv= 2)
        last_1_history = get_history(session_id=request.sessionId,num_conv=1)
        last_4_history = get_history(session_id=request.sessionId,num_conv=4)
        if last_1_history == "":
            last_1_history = "No previous chat"
        
        prompt=dashboard_standalone_prompt.format(query=query,previous_conversation=last_4_history)
        standalone_query=GroqLLM().run_standalone(prompt).replace("Standalone query :","").replace("Standalone query:","").strip()
        
        greetings_score, greetings_answer, greetings_intent  = greetings_data(query,"","")

        print("--------------------->",greetings_score, greetings_answer, greetings_intent )
        if greetings_score>=0.8 and greetings_intent=="greetings":
            html=[]

            logger.info(f"Greetings --------- > {greetings_score}>> {greetings_answer} >> {greetings_intent}")
            final_response=greetings_answer.replace("abcxyz","Business Intelligence Platform")
        else:
            if selectedDashImgUrl != "":
                countt = get_count(request.sessionId,request.selectedDashImgUrl)
                html=[]
                if countt==1:
                    print("=========<imgurl>==========",selectedDashImgUrl)
                    heading= selected_chart_heading_capturing(selectedDashImgUrl)
                    print("Captured heading >> ",heading)
                    
                    try:
                        sql_query = query_generator(query)

                        conn = sqlite3.connect(db_file)
                        dashboard_context = pd.read_sql_query(sql_query, conn)
                        print(dashboard_context)
                        conn.close()

                    except:
                        dashboard_context = ""

                    prompt=final_selected_img_prompt.format(context=dashboard_context,history=last_4_history,user_query=query)
                    final_response = GroqLlamaVision().run(prompt,selectedDashImgUrl)
                    
                    response=BeautifulSoup(final_response, "html.parser").get_text()
                        
                    update_history(session_id=request.sessionId,user_input=query,bot_response=response)
                else:
                    print("=========<imgurl>==========",selectedDashImgUrl)
                    heading= selected_chart_heading_capturing(selectedDashImgUrl)
                    print("Captured heading >> ",heading)
                    
                    try:
                        sql_query = query_generator(standalone_query)

                        conn = sqlite3.connect(db_file)
                        dashboard_context = pd.read_sql_query(sql_query, conn)
                        print(dashboard_context)
                        conn.close()

                    except:
                        dashboard_context = ""

                    prompt=final_selected_img_prompt.format(context=dashboard_context,history=last_4_history,user_query=standalone_query)
                    final_response = GroqLlamaVision().run(prompt,selectedDashImgUrl)
                    
                    response=BeautifulSoup(final_response, "html.parser").get_text()
                        
                    update_history(session_id=request.sessionId,user_input=standalone_query,bot_response=response)

            else:
                else_count ="else_count"  
                print("ppplllooottt")                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        
                count=get_else_count(request.sessionId,else_count)
                if count ==1:
                    print("ppplllooottt2")
                    code=""
                    context=""
                    max_tries=1
                    print("ppplllooottt3")
                    plot = plot_classification(query)
                    print("ppplllooottt4")

                    if plot == 'needed':
                        print("sss")
                        while max_tries<=2:
                            print(f"IN try {max_tries}")
                            code=dashboard_code_generation(query,code,request.sessionId)
                            images_html,error_message=CodeRunner(code,request.sessionId)
                            code+="\nError Message :\n"+error_message
                            max_tries+=1
                            if images_html!=[]:
                                break
                    
                        
                        with open(f"{text_output_path}","r") as file:
                            context=file.read()

                        html=[url for url in images_html if url.split(".")[-1]=="html"]
                        image_urls=[asyncio.run(take_screenshot(url)) for url in html ]
                        print("image_url..>> ",image_urls)
                        
                                                    
                        replace_sentence="To know about that I require further clarification to ensure accuracy. Could you please provide more details or specify the exact requirements?"
                        context=context.replace("0.0",replace_sentence).replace(" 0 ",replace_sentence).replace("Unknown",replace_sentence)

                        print(context)

                        if context!="" and html!=[]:
                            image_summary=""
                            image_explanations = [TogetherImage().run(query,image_url) for image_url in image_urls if image_url.split(".")[-1] in ["png"]]
                            image_explanations=image_explanations[0]
                            print("image_explanations--->>>\n",image_explanations)
                            for i in ["no chart","blank","empty"]:
                                if i in image_explanations.lower(): 
                                    image_summary=""
                                    html=[]
                                    break
                                    
                            else:
                                image_relevance= get_chart_explanation(query,image_urls[0]).lower().replace("*","").replace(".","").strip()
                                print("image_relevance--->>> : ",image_relevance)
                                
                                image_summary=image_explanations
                                
                                    

                            context = "ACCURATE CONTEXT :\n"+context+"Image summary :\n"+image_summary
                            
                            final_response = SuperAgent_plot_response(query, context,last_4_history)

                        elif context!="" and html==[]:
                            
                            context="ACCURATE CONTEXT :\n"+context+"\n"+"dashboard_plot_data"
                            final_response = SuperAgentResponse_dashboard(query, context,last_4_history)
                        else:

                            context="dashboard_plot_data"
                            final_response = SuperAgentResponse_dashboard(query, context,last_4_history)
                            
                        

                        final_response=re.sub(
                            r'(<div class="tablehtml">.*?</div>)',
                            lambda m: m.group(1).replace('\n', ''),
                            final_response,
                            flags=re.DOTALL
                            )
                        
                    else:
                        html=[]
                                                    
                        sql_query = query_generator(query)

                        conn = sqlite3.connect(db_file)
                        result_df = pd.read_sql_query(sql_query, conn)
                        print(result_df)
                        conn.close()

                        final_response = SuperAgentResponse_dashboard(query,result_df,history='')
                            



                           
                                


                    update_history(session_id=request.sessionId,user_input=query,bot_response=final_response)
                                # final_response = markdown.markdown(final_response,extensions=['markdown.extensions.tables'])
                    
    
        

                    
                else:
                    print("ppplllooottt2")
                    code=""
                    context=""
                    max_tries=1
                    print("ppplllooottt3")
                    plot = plot_classification(standalone_query)
                    print("ppplllooottt4")

                    if plot == 'needed':
                        print("sss")
                        while max_tries<=2:
                            print(f"IN try {max_tries}")
                            code=dashboard_code_generation(standalone_query,code,request.sessionId)
                            images_html,error_message=CodeRunner(standalone_query,request.sessionId)
                            code+="\nError Message :\n"+error_message
                            max_tries+=1
                            if images_html!=[]:
                                break
                    
                        
                        with open(f"{text_output_path}","r") as file:
                            context=file.read()

                        html=[url for url in images_html if url.split(".")[-1]=="html"]
                        image_urls=[asyncio.run(take_screenshot(url)) for url in html ]
                        print("image_url..>> ",image_urls)
                                                    
                        replace_sentence="To know about that I require further clarification to ensure accuracy. Could you please provide more details or specify the exact requirements?"
                        context=context.replace("0.0",replace_sentence).replace(" 0 ",replace_sentence).replace("Unknown",replace_sentence)

                        print(context)

                        if context!="" and html!=[]:
                            image_summary=""
                            image_explanations = [TogetherImage().run(standalone_query,image_url) for image_url in image_urls if image_url.split(".")[-1] in ["png"]]
                            image_explanations=image_explanations[0]
                            print("image_explanations--->>>\n",image_explanations)
                            for i in ["no chart","blank","empty"]:
                                if i in image_explanations.lower(): 
                                    image_summary=""
                                    html=[]
                                    break
                                    
                            else:
                                image_relevance= get_chart_explanation(standalone_query,image_urls[0]).lower().replace("*","").replace(".","").strip()
                                print("image_relevance--->>> : ",image_relevance)
                                
                                image_summary=image_explanations
                                
                                    

                            context = "ACCURATE CONTEXT :\n"+context+"Image summary :\n"+image_summary
                            
                            final_response = SuperAgent_plot_response(standalone_query, context,last_4_history)

                        elif context!="" and html==[]:
                            
                            context="ACCURATE CONTEXT :\n"+context+"\n"+"dashboard_plot_data"
                            final_response = SuperAgentResponse_dashboard(standalone_query, context,last_4_history)
                        else:

                            context="dashboard_plot_data"
                            final_response = SuperAgentResponse_dashboard(standalone_query, context,last_4_history)
                            
                        

                        final_response=re.sub(
                            r'(<div class="tablehtml">.*?</div>)',
                            lambda m: m.group(1).replace('\n', ''),
                            final_response,
                            flags=re.DOTALL
                            )


                    else:
                        
                        
                        sql_query = query_generator(standalone_query)

                        conn = sqlite3.connect(db_file)
                        result_df = pd.read_sql_query(sql_query, conn)
                        print(result_df)
                        conn.close()

                        final_response = SuperAgentResponse_dashboard(standalone_query,result_df,current_memory)
                            


                    update_history(session_id=request.sessionId,user_input=standalone_query,bot_response=final_response)
                            # final_response = markdown.markdown(final_response,extensions=['markdown.extensions.tables'])
                
        self.response_builder = FullResponseBuilderNonStream()
        response = self.response_builder.build_response(request=request,response=[final_response],html=html)

        return response

