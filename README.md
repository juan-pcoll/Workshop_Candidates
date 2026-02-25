Project objective:
The objective of this project is to make a complete ETL pipeline that processes the raw file of candidates so it can be transformed with certain rules proposed before, then create a Data warehouse with the aplied using a Star Schema model in SQL server. 

The final goal is to be able to aply KPI's that are important to take decision, with these KPI's we can realize with the help of visualizations different tendencies, distributions and rates that must be analysed after this work is done. 
This project integrates: Python, SQL server and can also be desplayed on a Power BI dashboard using SQL server express

Star Schema design decisions:

This design was thinked to simplify analytical queries improving the performance for aggregations. It sepearates from the raw file, different dimensional tables that are perfect to measure specific characteristics or queries if wanted. 

----- Content -----
Fact table:

- fact_aplications:
application_id (PK)
candidate_key (FK)
country_key (FK)
seniority_key (FK)
date_key (FK)
technology_key (FK)
yoe
code_challenge_score
technical_interview_score
is_hired (0/1)

Dimensional tables:

- dim_candidate
candidate_key (PK)
first_name
last_name
email

- dim_country 
country_key (PK)
country_name

- dim technology
technology_key (PK)
technology_name

- dim_date
date_key (PK)
full_date
year
month
day
quarter 

- dim_seniority
seniority_key(PK)
seniority_level

Grain definition:
The grain definition says that there is a record per candidate application, which means that every single row represents a single application with all the columns that it implicates, like including if it is hired or not.

ETL logic: 
1. Extract 
In this phase we take a raw file used in thise case, candidates.csv. Which saves 50000 rows of candidates applications. Extract.py verify the file path and encoding it so it won't fail while processing the extract phase.
 
2. Transform
In this phase we put the different rules we want. In this case we clean the file standarizing the data into a type it won't generate any mistake in the process. Also we aplied the hired rule so it automaticaly dispair with a 0 the people that are not hired, and with a 1 the people are hired. This restriction is aplied after verifying if the candidate had +7 at the code challenge score and the technical interview score. 

In this face we also create the fact table and the dimensional tables with their respective keys. Those dimensional are those before named.

3. Load
This phase is to create the connection with the data warehouse, creating the schema before shown. So it takes the connection string to connect with SQL server express, and using this same program we can test the queries we want.

Data quality assumptions:
-A candidate is hired if it achieve more than 7 of score at the the code challenge and technical interview score.
-Duplicated applications don't exist. 
-Application dates are valid and formatted 

How to run the project: 
First of all you need to install the dependencies needed to run this project:

Create a python enviroment

pip install pandas sqlalchemy pyodbc matplotlib

Then ensure the SQL Server (SQLExpress)

With these dependencies you will be able to run the program using "python main.py" so the program start.
First you need to run the ETL with the menu option so the KPI's and visualizations will work. After excecuting the ETL you can see them. 
After connecting to a SQL server express, you can open a visualization program like Power BI or Tableau to create a dashboard using the transformed data. 

Example outputs:

After "python main.py"

Candidates Run
1: Run ETL
2: Show KPIs
3: KPIs Visualization 
4: Exit
Choose option: 1
Running ETL...
Columns detected: ['First Name', 'Last Name', 'Email', 'Application Date', 'Country', 'YOE', 'Seniority', 'Technology', 'Code Challenge Score', 'Technical Interview Score']
>>> TRANSFORM DATA EXECUTED
Columns after normalization: ['first_name', 'last_name', 'email', 'application_date', 'country', 'yoe', 'seniority', 'technology', 'code_challenge_score', 'technical_interview_score']
Total columns: 10
Actual columns: {'last_name', 'email', 'first_name', 'application_date', 'country', 'technology', 'technical_interview_score', 'code_challenge_score', 'yoe', 'seniority'}
Missing columns: set()
Extra columns: set()
✅ Data loaded into SQL Server successfully.
ETL completed.

Candidates Run
1: Run ETL
2: Show KPIs
3: KPIs Visualization
4: Exit
Choose option: 2
KPI MENU
Please select the KPI you want to see
1: Hires by Technology
2: Hires by Year
3: Hires by Seniority
4: Hired by country
5: Technology Success rate
6: Hire Rate
7: Back
Select option: 1
KPI MENU
Please select the KPI you want to see
1: Hires by Technology
2: Hires by Year
3: Hires by Seniority
4: Hired by country
5: Technology Success rate
6: Hire Rate
7: Back
Select option: 1
                                 technology  total_hires
0                          Game Development        75456
1                                    DevOps        71712
2                     System Administration        42768
3                  Adobe Experience Manager        41184
4                 Development - CMS Backend        41040
5                   Database Administration        40608
6                            Client Success        39024
7                    Development - Frontend        38448
8                                  Security        38448
9                                  Mulesoft        37728
10                                QA Manual        37584
11                               Salesforce        37152
12                    Development - Backend        37008
13                            Data Engineer        37008
14  Business Analytics / Project Management        36720
15                    Business Intelligence        36720
16               Development - CMS Frontend        36576
17                  Development - FullStack        36576
18                      Security Compliance        36000
19                                   Design        35856
20                            QA Automation        34992
21                                    Sales        34560
22        Social Media Community Management        34272
23                        Technical Writing        32400
KPI MENU

And it goes with the rest, the menu is really intuitive so its easy to understand and see; the KPI's and the visualization.