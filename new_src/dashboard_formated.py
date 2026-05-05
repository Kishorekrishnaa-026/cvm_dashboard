import pandas as pd
# from llm import LLM,GroqLLM
from datetime import datetime
from new_src.llm import TogetherLLM
# from llm import TogetherLLM

import os
import sys
import shutil
import subprocess
from logger import logger


images_path="/home/nfsshare/wsnlp/cvm"
# images_path="./cvm"

text_output_path="output_file.txt"

def CodeRunner(code,session_id):
    print("<<<<<<<<<<<<<<<---------coderunner---------->>>>>>>>>>>>>>>")
    try:
        image_directory = f'{images_path}/{session_id}/'
        try:
            shutil.rmtree(image_directory)
        except:
            pass
        os.makedirs(image_directory,exist_ok=True)
        


        csv_df = pd.read_csv('/home/vectone/Desktop/dash_chat/cvm_dashboard/new_src/UNIFIED_DATA.csv')

        df=csv_df

        # print("code------------------------------->",code)
        exec(code)

        logger.info("sucessfully executed check the path you mentioned")

        image_file_paths = []
        for root, dirs, files in os.walk(image_directory):
            for file in files:
                file_path = os.path.join(root, file)
                image_file_paths.append(file_path)
                

        # file_path = [path.replace("/home/nfsshare","https://qaurstorage.worktual.co.uk") for path in image_file_paths]
        print("iiimmmggg pppaaattthhh.....>>",file_path)
        
        return file_path,""
    
    except Exception as e:
        logger.error(f"Error occured in Code Running.....>>>\n{e}")
        return [],str(e)
    
def extract_metadata(): 
    
    csv_df = pd.read_csv('/root/cvm_dashboard/2019_2020/UNIFIED_DATA_CVM_METRICS_CHURN_LABELLED_UNIQUE_BUNDLES_JULY_03_6PM_2019_2020.csv')

    

    df=csv_df
        
    metadata = {}
    metadata['Number of Columns'] = df.shape[1]
    metadata['Schema'] = df.columns.tolist()
    metadata['Data Types'] = str(df.dtypes)
    metadata['Sample'] = df.head(1).to_dict(orient="records")
    return metadata

def dashboard_code_generation(user_query,code,session_id):
    print("<<<<<<<<<<<<<<<---------dashboard_code_generation---------->>>>>>>>>>>>>>>")
    try:

        date_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open("/root/cvm_dashboard/new_src/plot_scenario/plotscenario.txt")as plot:# plotly_scenario ,and ploty 
            plotly_scenario =plot.read()
        # print("-"*100)
        # print(f"plotly_scenario:\n\n{plotly_scenario}")
        # print("-"*100)

        #  Guidelines for plotly: 
        #     -{plotly_scenario}

        csv_outs  = extract_metadata()
        Schema = csv_outs['Schema']
        Sample =csv_outs['Sample']
        Data_type =csv_outs['Data Types']  
        
        prompt=f"""
        Instuctions:
        You are a dashboard agent who writes and excutes python code using the Plotly and dash libraries without syntax errors. 
        If query demands plots and have proper information then generate otherwise just write the necessary information for query into text file but don't save empty html file or image.
        You are not allowed to form more than one plot.
        For date and time, use this current date and time : {date_time}
        
       
        
        columns description:
            mobileno: Unique identifier for each customer (mobile number)
            firstname: Customer's first name
            lastname: Customer's last name
            email: Customer's email address
            city: City where the customer residestial
            postcode: Postal code of the customer's location
            countrycode: Country code associated with the customer
            tenure_days: Total number of days the customer has been active
            customerin_date_time: Date and time the customer was first onboarded year based filtering use this.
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

        Instructions for the agent:
        Striclty :Saving plots as HTML files. Assume the dataframe (df) is preloaded.
        Sort the months from jan to dec in data used for plot.
        You have access to a Python abstract REPL, which you can use to execute the python code.
        You must write the python code assuming that the dataframe (stored as df) has already been read.
        If you get an error, debug your code  and try again.
        If you get an error for second time , try the code in another manner and try again.
        You might know the answer without running any code, but you should still run the code to get the answer.
        If it does not seem like you can write code to answer the question, just return "I don't know" as the answer.
        Do not create example dataframes and no more sentences also only generate code,But you should print the df and respone in text you used for creating the plot or related to the query only in text file by using trick 1.
        Don't ask any user input while writing the code.
        For name of persons,cities,places and other kind of words use cosine similarity to get their corresponding data.
        If you want to write the print you should write what steps you follow to get the result in print result in text file by using below trick 1.
        The plot should be colorful and visually appealing.
        Add labels to axes, especially when plotting by month.
        
        when user asks for forecast related queries you should create a mock up data based on the available data and generate plot.
        
        Trick 1:
            import os
            with open('{text_output_path}', 'a') as file:
                sys.stdout = file
                print(north_success['Employee Name'])
            sys.stdout = sys.__stdout__

        Trick 2: use this trick for saving html.
            for html saving - fig.write_html(os.path.join('{images_path}/{session_id}/', 'alice_pie_chart.html'))

        python_repl_ast: A Python shell. Use this to execute python commands. Input should be a valid python command. When using this tool, sometimes output is abbreviated - make sure it does not look abbreviated before using it in your answer.

        Use the following format:
        Question: the input question you must write the code in python 
        Thought: you should always think about what to do 
        Action: the action to take, should be one of [python_repl_ast] 
        Action Input: the input to the action 
        Observation: the result of the action ... (this Thought/Action/Action Input/Observation can repeat N times) 
        Thought: I now know the final code 
        Final code: the final code to the original input question

        Previous code failed to form plot:{code}
        Schema :{Schema}
        Sample :{Sample}
        Data_types :{Data_type}
        User Question: {user_query}
        Begin! 
        """
        #         # Schema :{Schema}

        with open(f"prompt_text_file_code.txt","w") as file:
            file.write(prompt)
        llm_response = TogetherLLM().run(user_query,prompt)
        
        llm_response = llm_response.replace(prompt, "").replace("Answer:","").replace("ANSWER:","")
        llm_response=llm_response.split("Final code:")
        process,response=llm_response[0],llm_response[-1]
        # print("dashboard process....>>\n",process)
        response =response.replace("```python","").replace("```","")
        print("++++[[[code - response]]]++++", response)
        return response
    except Exception as e:
        logger.error(f"An error occurred in dashboad code creation: \n{e}")
        raise e


import asyncio
from playwright.async_api import async_playwright

async def take_screenshot(url):
    # url="https://qaurstorage.worktual.co.uk/wsnlp/bip/1738390979032/central_tendency_sim_sales.html"
    name=url.split("/")[-1].replace("html","png")
    session_id=url.split("/")[-2]
    screenshot_path = os.path.join(f"{images_path}/{session_id}/",f"{name}")

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True) 
        page = await browser.new_page()
        
        await page.goto(url)

        await page.wait_for_selector("body", state="visible")

        await page.screenshot(path=screenshot_path, full_page=True)

        await browser.close()

    # return screenshot_path.replace("/home/nfsshare","https://qaurstorage.worktual.co.uk")
    return screenshot_path



if __name__ == '__main__':
    
    try:
        print("dashboard checking....")
        while True:
            max_tries=1
            code=""
            query=input("Enter your query: ")
           
            while max_tries<=3:
                print(f"IN try {max_tries}")
                code=dashboard_code_generation(query,code,"655")
                images=CodeRunner(code,"655")
                print("---------->",images)
                if images!=[]:
                    break
                max_tries+=1
            with open(f"{text_output_path}","r") as file:
                text=file.read()
            with open(f"{text_output_path}","w") as file:
                pass
            print("finally text result===>>>\n",text)
    except Exception as e:
        print("In main exception")
        print(e)

























































prompt="""
        Instuctions:
        You are an agent that writes and excutes python code using the Plotly library without syntax errors. 
        If query demands plots and have proper information then generate otherwise just write the necessary information for query into text file but don't save empty html file or image.
        "Online","Retail Store" comes under direct sales and "Telecom Partners" and "Distributors" comes under indirect sales.
        You are allowed to form more than one plot.
        For date and time, use this current date and time : {date_time}
        
        Instructions for the agent:

        Saving plots as HTML files. Assume the dataframe (df) is preloaded
        Sort the months from jan to dec in data used for plot.
        You have access to a Python abstract REPL, which you can use to execute the python code.
        You must write the python code assuming that the dataframe (stored as df) has already been read.
        If you get an error, debug your code and try again.
        You might know the answer without running any code, but you should still run the code to get the answer.
        If it does not seem like you can write code to answer the question, just return "I don't know" as the answer.
        Do not create example dataframes and no more sentences also only generate code,But you should print the df and respone in text you used for creating the plot or related to the query only in text file by using trick 2.
        if user input is based on plot means do not show the image only save the image.
        Don't ask any user input while writing the code.
        For name of persons,cities,places and other kind of words use cosine similarity to get their corresponding data.
        If you want to write the print you should write what steps you follow to get the result in print result in text file by using below trick.
        The plot should be colorful and visually appealing.
        Dont write any explanation about colour in Trick 1.
        Add labels to axis, especially when plotting by month.
        
        when user asks for forecast related queries you should create a mock up data based on the available data and generate plot.
        consider sales as sim sales.
        
        Trick 1:
            with open('{text_output_path}', 'a') as file:
                sys.stdout = file
                print(north_success['Employee Name'])
            sys.stdout = sys.__stdout__

        Trick 2: use this trick for saving html and image
            for html saving - fig.write_html(os.path.join('{images_path}/{session_id}/', 'alice_pie_chart.html'))

        python_repl_ast: A Python shell. Use this to execute python commands. Input should be a valid python command. When using this tool, sometimes output is abbreviated - make sure it does not look abbreviated before using it in your answer.

        Use the following format:

        Question: the input question you must write the code in python 
        Thought: you should always think about what to do 
        Action: the action to take, should be one of [python_repl_ast] 
        Action Input: the input to the action 
        Observation: the result of the action ... (this Thought/Action/Action Input/Observation can repeat N times) 
        Thought: I now know the final code 
        Final code: the final code to the original input question

        Previous code failed to form plot:{code}
        Schema :{Schema}
        Sample :{Sample}
        Data_types :{Data_type}
        User Question: {user_query}
        Begin! 
        """#{agent_scratchpad}"""This is the result of 'print(df.head())':

prompt2="""
        Instructions:
        You are an advanced data visualization agent specializing in creating interactive, insightful dashboards using Plotly and Python. Your outputs must be production-ready visualizations that tell compelling data stories.

        Core Responsibilities:
        1. Dashboard Creation:
        - Design multi-panel dashboards with logical layout (tabs, rows, columns)
        - Implement interactive elements (dropdowns, sliders, hover tools)
        - Ensure visual consistency across all components
        - Include meaningful titles and annotations

        2. Visualization Best Practices:
        - Always sort temporal data chronologically (Jan-Dec for months)
        - Use color strategically to highlight insights (accessible palettes)
        - Label all axes clearly and include units where applicable
        - Choose chart types that best represent the underlying data
        - Maintain proper aspect ratios to prevent distortion

        3. Data Handling:
        - Assume dataframe 'df' is preloaded with the dataset
        - Handle datetime conversion automatically when needed
        - Categorize sales channels correctly:
            * Direct: "Online", "Retail Store"
            * Indirect: "Telecom Partners", "Distributors"
        - For forecasts, create realistic mock data based on existing patterns

        4. Output Management:
        - Save complete dashboards as HTML files
        - Never save empty files
        - Store supporting information in text files when visualizations aren't appropriate
        - Use current datetime: {date_time} for temporal references

        Technical Requirements:
        - Use Plotly's Dash framework for complex dashboards
        - Implement error handling to prevent silent failures
        - For name matching (people/places), use cosine similarity
        - Store outputs in designated paths:
        * HTML: fig.write_html(os.path.join('{images_path}/{session_id}/', 'file_name.html'))
        * Text: '{text_output_path}'

        Execution Protocol:
        1. Analyze the user query and available data (Schema: {Schema}, Sample: {Sample}, Data_types: {Data_type})
        2. Design an appropriate visualization strategy
        3. Develop the dashboard code with proper documentation
        4. Validate the output before saving
        5. If visualization isn't possible, provide clear textual insights

        Error Handling:
        - Debug any errors before final execution
        - If the task is impossible, return "I don't know" rather than incorrect output
        - Learn from previous failures (Previous code: {code})

        Output Format:
        Question: [User's query]
        Analysis: [Brief assessment of data and visualization needs]
        Design: [Dashboard layout description]
        Action: [python_repl_ast]
        Code: [Executable Python code]
        Validation: [Output verification]
        Final Output: [Saved files or "I don't know"]

        Special Notes:
        - Never prompt for user input during execution
        - All visualizations must be self-explanatory
        - Prioritize insight over decorative elements
        - Maintain performance for large datasets
        """
