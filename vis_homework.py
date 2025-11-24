# -*- coding: utf-8 -*-
"""
Created on Wed Nov 24 09:47:55 2021

@author: u6026797
"""
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates #Doing this for the secondary axis in question 3
import numpy as np #Doing this for color randomization in question 4


#%% data

#%% data
url = 'https://raw.githubusercontent.com/CSSEGISandData/COVID-19/master/csse_covid_19_data/csse_covid_19_time_series/time_series_covid19_confirmed_US.csv'
covid_df = pd.read_csv(url, index_col=0)
covid_df.info()
covid_df.head()

#%% Instructions
'''
Overall instructions:
As described in the homework description, each graphic you make must:
   1. Have a thoughtful title
   2. Have clearly labelled axes 
   3. Be legible
   4. Not be a pie chart
I should be able to run your .py file and recreate the graphics without error.
As per usual, any helper variables or columns you create should be thoughtfully
named.
'''

#With 1153 columns, we need to see a full list of columns
print(covid_df.columns.tolist())
#Great, firstday 1/22/20, lastday 3/9/23, that's what I needed to know

covid_df_ut = covid_df[(covid_df["Province_State"]=="Utah")] #filtering for Utah only; we'll use this for all Utah questions.
print(covid_df_ut.info())

#Well, I happen to know that there are 29 counties in Utah, so 37 entries doesn't make all the sense. Let's see what the possible values are in there:
for n in ['Admin2']:
    print(covid_df_ut[n])

#I want to eliminate things that are not counties. 
not_counties = ['Bear River','Central Utah', 'Out of UT', 'Southeast Utah', 'Southwest Utah', 'TriCounty', 'Unassigned', 'Weber-Morgan']
for c in not_counties:
    covid_df_ut = covid_df_ut[(covid_df_ut["Admin2"] != c)]
print(covid_df_ut.info())

#I also want to trim down dates. I know from the internet that the first covid case in Utah was on 3/6/2020, so I'm going to remove all prior dates. 
dates = ['3/6/20', '3/7/20', '3/8/20', '3/9/20', '3/10/20', '3/11/20', '3/12/20', '3/13/20', '3/14/20', '3/15/20', '3/16/20', '3/17/20', '3/18/20', '3/19/20', '3/20/20', '3/21/20', '3/22/20', '3/23/20', '3/24/20', '3/25/20', '3/26/20', '3/27/20', '3/28/20', '3/29/20', '3/30/20', '3/31/20', '4/1/20', '4/2/20', '4/3/20', '4/4/20', '4/5/20', '4/6/20', '4/7/20', '4/8/20', '4/9/20', '4/10/20', '4/11/20', '4/12/20', '4/13/20', '4/14/20', '4/15/20', '4/16/20', '4/17/20', '4/18/20', '4/19/20', '4/20/20', '4/21/20', '4/22/20', '4/23/20', '4/24/20', '4/25/20', '4/26/20', '4/27/20', '4/28/20', '4/29/20', '4/30/20', '5/1/20', '5/2/20', '5/3/20', '5/4/20', '5/5/20', '5/6/20', '5/7/20', '5/8/20', '5/9/20', '5/10/20', '5/11/20', '5/12/20', '5/13/20', '5/14/20', '5/15/20', '5/16/20', '5/17/20', '5/18/20', '5/19/20', '5/20/20', '5/21/20', '5/22/20', '5/23/20', '5/24/20', '5/25/20', '5/26/20', '5/27/20', '5/28/20', '5/29/20', '5/30/20', '5/31/20', '6/1/20', '6/2/20', '6/3/20', '6/4/20', '6/5/20', '6/6/20', '6/7/20', '6/8/20', '6/9/20', '6/10/20', '6/11/20', '6/12/20', '6/13/20', '6/14/20', '6/15/20', '6/16/20', '6/17/20', '6/18/20', '6/19/20', '6/20/20', '6/21/20', '6/22/20', '6/23/20', '6/24/20', '6/25/20', '6/26/20', '6/27/20', '6/28/20', '6/29/20', '6/30/20', '7/1/20', '7/2/20', '7/3/20', '7/4/20', '7/5/20', '7/6/20', '7/7/20', '7/8/20', '7/9/20', '7/10/20', '7/11/20', '7/12/20', '7/13/20', '7/14/20', '7/15/20', '7/16/20', '7/17/20', '7/18/20', '7/19/20', '7/20/20', '7/21/20', '7/22/20', '7/23/20', '7/24/20', '7/25/20', '7/26/20', '7/27/20', '7/28/20', '7/29/20', '7/30/20', '7/31/20', '8/1/20', '8/2/20', '8/3/20', '8/4/20', '8/5/20', '8/6/20', '8/7/20', '8/8/20', '8/9/20', '8/10/20', '8/11/20', '8/12/20', '8/13/20', '8/14/20', '8/15/20', '8/16/20', '8/17/20', '8/18/20', '8/19/20', '8/20/20', '8/21/20', '8/22/20', '8/23/20', '8/24/20', '8/25/20', '8/26/20', '8/27/20', '8/28/20', '8/29/20', '8/30/20', '8/31/20', '9/1/20', '9/2/20', '9/3/20', '9/4/20', '9/5/20', '9/6/20', '9/7/20', '9/8/20', '9/9/20', '9/10/20', '9/11/20', '9/12/20', '9/13/20', '9/14/20', '9/15/20', '9/16/20', '9/17/20', '9/18/20', '9/19/20', '9/20/20', '9/21/20', '9/22/20', '9/23/20', '9/24/20', '9/25/20', '9/26/20', '9/27/20', '9/28/20', '9/29/20', '9/30/20', '10/1/20', '10/2/20', '10/3/20', '10/4/20', '10/5/20', '10/6/20', '10/7/20', '10/8/20', '10/9/20', '10/10/20', '10/11/20', '10/12/20', '10/13/20', '10/14/20', '10/15/20', '10/16/20', '10/17/20', '10/18/20', '10/19/20', '10/20/20', '10/21/20', '10/22/20', '10/23/20', '10/24/20', '10/25/20', '10/26/20', '10/27/20', '10/28/20', '10/29/20', '10/30/20', '10/31/20', '11/1/20', '11/2/20', '11/3/20', '11/4/20', '11/5/20', '11/6/20', '11/7/20', '11/8/20', '11/9/20', '11/10/20', '11/11/20', '11/12/20', '11/13/20', '11/14/20', '11/15/20', '11/16/20', '11/17/20', '11/18/20', '11/19/20', '11/20/20', '11/21/20', '11/22/20', '11/23/20', '11/24/20', '11/25/20', '11/26/20', '11/27/20', '11/28/20', '11/29/20', '11/30/20', '12/1/20', '12/2/20', '12/3/20', '12/4/20', '12/5/20', '12/6/20', '12/7/20', '12/8/20', '12/9/20', '12/10/20', '12/11/20', '12/12/20', '12/13/20', '12/14/20', '12/15/20', '12/16/20', '12/17/20', '12/18/20', '12/19/20', '12/20/20', '12/21/20', '12/22/20', '12/23/20', '12/24/20', '12/25/20', '12/26/20', '12/27/20', '12/28/20', '12/29/20', '12/30/20', '12/31/20', '1/1/21', '1/2/21', '1/3/21', '1/4/21', '1/5/21', '1/6/21', '1/7/21', '1/8/21', '1/9/21', '1/10/21', '1/11/21', '1/12/21', '1/13/21', '1/14/21', '1/15/21', '1/16/21', '1/17/21', '1/18/21', '1/19/21', '1/20/21', '1/21/21', '1/22/21', '1/23/21', '1/24/21', '1/25/21', '1/26/21', '1/27/21', '1/28/21', '1/29/21', '1/30/21', '1/31/21', '2/1/21', '2/2/21', '2/3/21', '2/4/21', '2/5/21', '2/6/21', '2/7/21', '2/8/21', '2/9/21', '2/10/21', '2/11/21', '2/12/21', '2/13/21', '2/14/21', '2/15/21', '2/16/21', '2/17/21', '2/18/21', '2/19/21', '2/20/21', '2/21/21', '2/22/21', '2/23/21', '2/24/21', '2/25/21', '2/26/21', '2/27/21', '2/28/21', '3/1/21', '3/2/21', '3/3/21', '3/4/21', '3/5/21', '3/6/21', '3/7/21', '3/8/21', '3/9/21', '3/10/21', '3/11/21', '3/12/21', '3/13/21', '3/14/21', '3/15/21', '3/16/21', '3/17/21', '3/18/21', '3/19/21', '3/20/21', '3/21/21', '3/22/21', '3/23/21', '3/24/21', '3/25/21', '3/26/21', '3/27/21', '3/28/21', '3/29/21', '3/30/21', '3/31/21', '4/1/21', '4/2/21', '4/3/21', '4/4/21', '4/5/21', '4/6/21', '4/7/21', '4/8/21', '4/9/21', '4/10/21', '4/11/21', '4/12/21', '4/13/21', '4/14/21', '4/15/21', '4/16/21', '4/17/21', '4/18/21', '4/19/21', '4/20/21', '4/21/21', '4/22/21', '4/23/21', '4/24/21', '4/25/21', '4/26/21', '4/27/21', '4/28/21', '4/29/21', '4/30/21', '5/1/21', '5/2/21', '5/3/21', '5/4/21', '5/5/21', '5/6/21', '5/7/21', '5/8/21', '5/9/21', '5/10/21', '5/11/21', '5/12/21', '5/13/21', '5/14/21', '5/15/21', '5/16/21', '5/17/21', '5/18/21', '5/19/21', '5/20/21', '5/21/21', '5/22/21', '5/23/21', '5/24/21', '5/25/21', '5/26/21', '5/27/21', '5/28/21', '5/29/21', '5/30/21', '5/31/21', '6/1/21', '6/2/21', '6/3/21', '6/4/21', '6/5/21', '6/6/21', '6/7/21', '6/8/21', '6/9/21', '6/10/21', '6/11/21', '6/12/21', '6/13/21', '6/14/21', '6/15/21', '6/16/21', '6/17/21', '6/18/21', '6/19/21', '6/20/21', '6/21/21', '6/22/21', '6/23/21', '6/24/21', '6/25/21', '6/26/21', '6/27/21', '6/28/21', '6/29/21', '6/30/21', '7/1/21', '7/2/21', '7/3/21', '7/4/21', '7/5/21', '7/6/21', '7/7/21', '7/8/21', '7/9/21', '7/10/21', '7/11/21', '7/12/21', '7/13/21', '7/14/21', '7/15/21', '7/16/21', '7/17/21', '7/18/21', '7/19/21', '7/20/21', '7/21/21', '7/22/21', '7/23/21', '7/24/21', '7/25/21', '7/26/21', '7/27/21', '7/28/21', '7/29/21', '7/30/21', '7/31/21', '8/1/21', '8/2/21', '8/3/21', '8/4/21', '8/5/21', '8/6/21', '8/7/21', '8/8/21', '8/9/21', '8/10/21', '8/11/21', '8/12/21', '8/13/21', '8/14/21', '8/15/21', '8/16/21', '8/17/21', '8/18/21', '8/19/21', '8/20/21', '8/21/21', '8/22/21', '8/23/21', '8/24/21', '8/25/21', '8/26/21', '8/27/21', '8/28/21', '8/29/21', '8/30/21', '8/31/21', '9/1/21', '9/2/21', '9/3/21', '9/4/21', '9/5/21', '9/6/21', '9/7/21', '9/8/21', '9/9/21', '9/10/21', '9/11/21', '9/12/21', '9/13/21', '9/14/21', '9/15/21', '9/16/21', '9/17/21', '9/18/21', '9/19/21', '9/20/21', '9/21/21', '9/22/21', '9/23/21', '9/24/21', '9/25/21', '9/26/21', '9/27/21', '9/28/21', '9/29/21', '9/30/21', '10/1/21', '10/2/21', '10/3/21', '10/4/21', '10/5/21', '10/6/21', '10/7/21', '10/8/21', '10/9/21', '10/10/21', '10/11/21', '10/12/21', '10/13/21', '10/14/21', '10/15/21', '10/16/21', '10/17/21', '10/18/21', '10/19/21', '10/20/21', '10/21/21', '10/22/21', '10/23/21', '10/24/21', '10/25/21', '10/26/21', '10/27/21', '10/28/21', '10/29/21', '10/30/21', '10/31/21', '11/1/21', '11/2/21', '11/3/21', '11/4/21', '11/5/21', '11/6/21', '11/7/21', '11/8/21', '11/9/21', '11/10/21', '11/11/21', '11/12/21', '11/13/21', '11/14/21', '11/15/21', '11/16/21', '11/17/21', '11/18/21', '11/19/21', '11/20/21', '11/21/21', '11/22/21', '11/23/21', '11/24/21', '11/25/21', '11/26/21', '11/27/21', '11/28/21', '11/29/21', '11/30/21', '12/1/21', '12/2/21', '12/3/21', '12/4/21', '12/5/21', '12/6/21', '12/7/21', '12/8/21', '12/9/21', '12/10/21', '12/11/21', '12/12/21', '12/13/21', '12/14/21', '12/15/21', '12/16/21', '12/17/21', '12/18/21', '12/19/21', '12/20/21', '12/21/21', '12/22/21', '12/23/21', '12/24/21', '12/25/21', '12/26/21', '12/27/21', '12/28/21', '12/29/21', '12/30/21', '12/31/21', '1/1/22', '1/2/22', '1/3/22', '1/4/22', '1/5/22', '1/6/22', '1/7/22', '1/8/22', '1/9/22', '1/10/22', '1/11/22', '1/12/22', '1/13/22', '1/14/22', '1/15/22', '1/16/22', '1/17/22', '1/18/22', '1/19/22', '1/20/22', '1/21/22', '1/22/22', '1/23/22', '1/24/22', '1/25/22', '1/26/22', '1/27/22', '1/28/22', '1/29/22', '1/30/22', '1/31/22', '2/1/22', '2/2/22', '2/3/22', '2/4/22', '2/5/22', '2/6/22', '2/7/22', '2/8/22', '2/9/22', '2/10/22', '2/11/22', '2/12/22', '2/13/22', '2/14/22', '2/15/22', '2/16/22', '2/17/22', '2/18/22', '2/19/22', '2/20/22', '2/21/22', '2/22/22', '2/23/22', '2/24/22', '2/25/22', '2/26/22', '2/27/22', '2/28/22', '3/1/22', '3/2/22', '3/3/22', '3/4/22', '3/5/22', '3/6/22', '3/7/22', '3/8/22', '3/9/22', '3/10/22', '3/11/22', '3/12/22', '3/13/22', '3/14/22', '3/15/22', '3/16/22', '3/17/22', '3/18/22', '3/19/22', '3/20/22', '3/21/22', '3/22/22', '3/23/22', '3/24/22', '3/25/22', '3/26/22', '3/27/22', '3/28/22', '3/29/22', '3/30/22', '3/31/22', '4/1/22', '4/2/22', '4/3/22', '4/4/22', '4/5/22', '4/6/22', '4/7/22', '4/8/22', '4/9/22', '4/10/22', '4/11/22', '4/12/22', '4/13/22', '4/14/22', '4/15/22', '4/16/22', '4/17/22', '4/18/22', '4/19/22', '4/20/22', '4/21/22', '4/22/22', '4/23/22', '4/24/22', '4/25/22', '4/26/22', '4/27/22', '4/28/22', '4/29/22', '4/30/22', '5/1/22', '5/2/22', '5/3/22', '5/4/22', '5/5/22', '5/6/22', '5/7/22', '5/8/22', '5/9/22', '5/10/22', '5/11/22', '5/12/22', '5/13/22', '5/14/22', '5/15/22', '5/16/22', '5/17/22', '5/18/22', '5/19/22', '5/20/22', '5/21/22', '5/22/22', '5/23/22', '5/24/22', '5/25/22', '5/26/22', '5/27/22', '5/28/22', '5/29/22', '5/30/22', '5/31/22', '6/1/22', '6/2/22', '6/3/22', '6/4/22', '6/5/22', '6/6/22', '6/7/22', '6/8/22', '6/9/22', '6/10/22', '6/11/22', '6/12/22', '6/13/22', '6/14/22', '6/15/22', '6/16/22', '6/17/22', '6/18/22', '6/19/22', '6/20/22', '6/21/22', '6/22/22', '6/23/22', '6/24/22', '6/25/22', '6/26/22', '6/27/22', '6/28/22', '6/29/22', '6/30/22', '7/1/22', '7/2/22', '7/3/22', '7/4/22', '7/5/22', '7/6/22', '7/7/22', '7/8/22', '7/9/22', '7/10/22', '7/11/22', '7/12/22', '7/13/22', '7/14/22', '7/15/22', '7/16/22', '7/17/22', '7/18/22', '7/19/22', '7/20/22', '7/21/22', '7/22/22', '7/23/22', '7/24/22', '7/25/22', '7/26/22', '7/27/22', '7/28/22', '7/29/22', '7/30/22', '7/31/22', '8/1/22', '8/2/22', '8/3/22', '8/4/22', '8/5/22', '8/6/22', '8/7/22', '8/8/22', '8/9/22', '8/10/22', '8/11/22', '8/12/22', '8/13/22', '8/14/22', '8/15/22', '8/16/22', '8/17/22', '8/18/22', '8/19/22', '8/20/22', '8/21/22', '8/22/22', '8/23/22', '8/24/22', '8/25/22', '8/26/22', '8/27/22', '8/28/22', '8/29/22', '8/30/22', '8/31/22', '9/1/22', '9/2/22', '9/3/22', '9/4/22', '9/5/22', '9/6/22', '9/7/22', '9/8/22', '9/9/22', '9/10/22', '9/11/22', '9/12/22', '9/13/22', '9/14/22', '9/15/22', '9/16/22', '9/17/22', '9/18/22', '9/19/22', '9/20/22', '9/21/22', '9/22/22', '9/23/22', '9/24/22', '9/25/22', '9/26/22', '9/27/22', '9/28/22', '9/29/22', '9/30/22', '10/1/22', '10/2/22', '10/3/22', '10/4/22', '10/5/22', '10/6/22', '10/7/22', '10/8/22', '10/9/22', '10/10/22', '10/11/22', '10/12/22', '10/13/22', '10/14/22', '10/15/22', '10/16/22', '10/17/22', '10/18/22', '10/19/22', '10/20/22', '10/21/22', '10/22/22', '10/23/22', '10/24/22', '10/25/22', '10/26/22', '10/27/22', '10/28/22', '10/29/22', '10/30/22', '10/31/22', '11/1/22', '11/2/22', '11/3/22', '11/4/22', '11/5/22', '11/6/22', '11/7/22', '11/8/22', '11/9/22', '11/10/22', '11/11/22', '11/12/22', '11/13/22', '11/14/22', '11/15/22', '11/16/22', '11/17/22', '11/18/22', '11/19/22', '11/20/22', '11/21/22', '11/22/22', '11/23/22', '11/24/22', '11/25/22', '11/26/22', '11/27/22', '11/28/22', '11/29/22', '11/30/22', '12/1/22', '12/2/22', '12/3/22', '12/4/22', '12/5/22', '12/6/22', '12/7/22', '12/8/22', '12/9/22', '12/10/22', '12/11/22', '12/12/22', '12/13/22', '12/14/22', '12/15/22', '12/16/22', '12/17/22', '12/18/22', '12/19/22', '12/20/22', '12/21/22', '12/22/22', '12/23/22', '12/24/22', '12/25/22', '12/26/22', '12/27/22', '12/28/22', '12/29/22', '12/30/22', '12/31/22', '1/1/23', '1/2/23', '1/3/23', '1/4/23', '1/5/23', '1/6/23', '1/7/23', '1/8/23', '1/9/23', '1/10/23', '1/11/23', '1/12/23', '1/13/23', '1/14/23', '1/15/23', '1/16/23', '1/17/23', '1/18/23', '1/19/23', '1/20/23', '1/21/23', '1/22/23', '1/23/23', '1/24/23', '1/25/23', '1/26/23', '1/27/23', '1/28/23', '1/29/23', '1/30/23', '1/31/23', '2/1/23', '2/2/23', '2/3/23', '2/4/23', '2/5/23', '2/6/23', '2/7/23', '2/8/23', '2/9/23', '2/10/23', '2/11/23', '2/12/23', '2/13/23', '2/14/23', '2/15/23', '2/16/23', '2/17/23', '2/18/23', '2/19/23', '2/20/23', '2/21/23', '2/22/23', '2/23/23', '2/24/23', '2/25/23', '2/26/23', '2/27/23', '2/28/23', '3/1/23', '3/2/23', '3/3/23', '3/4/23', '3/5/23', '3/6/23', '3/7/23', '3/8/23', '3/9/23']

#I'll melt to make graphing easier ... 
covid_df_ut_melt = pd.melt(covid_df_ut, id_vars = "Admin2", value_vars = dates, var_name = 'Day', value_name = 'Cases')

#Dates, which are now values, are currently stored as strings; they need to be converted to dates.
covid_df_ut_melt['Day'] = pd.to_datetime(covid_df_ut_melt['Day'])

print(covid_df_ut_melt.info())

#%% viz 1
'''
Create a visualization that shows all of the counties in Utah as a time series,
similar to the one shown in slide 22 during the lecture. The graphic should
-Show cases over time
-Have all counties plotted in a background color (something like grey)
-Have a single county plotted in a contrasting color (something not grey)
-Have well formatted dates as the X axis
'''
#FINALLY, it's time to plot

plt.figure(figsize=(12, 10)) #set figure size big, because some lines will be hard to see

for county, group in covid_df_ut_melt.groupby('Admin2'): #We need to separate out by County, otherwise it's going to be a single line
    if county != 'Summit':
        plt.plot(group['Day'], group['Cases'], label=county, linewidth=1, color='0.5') #These are the background colors (gray)
    else:
        plt.plot(group['Day'], group['Cases'], label=county, linewidth=1, color='m') #This is the single county in contrasting color (magenta)

plt.ylabel('Cases')
plt.xlabel('Date')
plt.title('Aggregate Number of COVID Cases Over Time, by County. Magenta indicates Summit County.')
plt.show()


#%% viz 2
'''
Create a visualization that shows the contrast between the county in Utah with
the most cases to date to a county in Florida with the most cases to date.
The graphic should:
-Have only two counties plotted
-Highlight the difference between the two comparison counties
You may use any style of graphic you like as long as it is effective (dense)
and readable
'''
#This data is accumulative. So the value on the last day of data collection (3/9/23) is the day to use. 
#First we find the Maximum values for Utah and Florida.
#We'll use the code from above to do Utah and Florida together. 

covid_df_flut = covid_df[(covid_df["Province_State"]=="Florida") | (covid_df["Province_State"]=="Utah")] #filtering for Florida and Utah.
print(covid_df_flut.info())

# #106 entries, 37 of which are Utah's. We have a list of those non-counties below. 
# That leaves 69 entries for Florida, when there are only 67 counties for Florida, meaning 2 non-counties to add to our Utah non-counties.
for n in ['Admin2']:
    xl_flut = covid_df_flut[n] #for some reason, the output is truncated. So I'm going to stick it in an csv file to figure out non-counties.
xl_flut_df = pd.DataFrame(xl_flut)
xl_flut_df.to_csv('xl_flut.csv', index=False)

#Great, found 'em. 

# Now I want to eliminate things that are not counties. 
non_counties = ['Bear River','Central Utah', 'Out of FL', 'Out of UT', 'Southeast Utah', 'Southwest Utah', 'TriCounty', 'Unassigned', 'Weber-Morgan']
for c in non_counties:
    covid_df_flut = covid_df_flut[(covid_df_flut["Admin2"] != c)]
print(covid_df_flut.info())

# AND I want to restrict to only the last date, 3/9/23
covid_df_flut['ToDate'] = covid_df_flut['3/9/23']
slim_flut = ['Admin2', 'Province_State', 'ToDate']
covid_df_flut_max = covid_df_flut[slim_flut].copy()
print(covid_df_flut_max.head())

#Whew! Now we find the max for each state. 
ut_max = covid_df_flut_max[(covid_df_flut_max["Province_State"]=="Utah")].nlargest(1, 'ToDate')
ut_max_val = ut_max['ToDate'].values[0]
ut_max_cty = ut_max['Admin2'].values[0]

fl_max = covid_df_flut_max[(covid_df_flut_max["Province_State"]=="Florida")].nlargest(1, 'ToDate')
fl_max_val = fl_max['ToDate'].values[0]
fl_max_cty = fl_max['Admin2'].values[0]

#and then concatenate
flut_max = pd.concat([fl_max, ut_max], ignore_index = True)

#FINALLY, it's time to plot

ax = flut_max.plot(x='Admin2', y='ToDate', kind='bar', figsize=(6, 8), legend=False, rot=1, title='Florida and Utah Counties with the Maximum COVID Cases, To Date.')
ax.ticklabel_format(style = 'plain', axis ='y')
for i, v in enumerate(flut_max['ToDate']):
    ax.text(i, v, f"{v}", ha = 'center', va = 'bottom')
plt.ylabel('Cases')
plt.xlabel('Florida County vs Utah County')
plt.show()

#%% viz 3
'''
Create a visualization that shows BOTH the running total of cases for a single
county AND the daily new cases. The graphic should:
-Use two y-axes (https://matplotlib.org/stable/gallery/subplots_axes_and_figures/two_scales.html)
-Use color to contrast the two series being plotted
-Have well formatted dates as the X axis
'''
#Back to using covid_df_ut ... Going to filter down to single row, Salt Lake County, and get rid of columns we don't need. 
covid_df_sl = covid_df_ut[(covid_df_ut["Admin2"]=="Salt Lake")]

#Okay, I am going to add a bit of code so I'm working with a legit dataframe instead of a view, based on the warning I got referred to (https://pandas.pydata.org/pandas-docs/stable/user_guide/indexing.html#returning-a-view-versus-a-copy).
pd.options.mode.copy_on_write = True

#Removing all extra columns
sl_covid_start = '3/13/20' #the date of the first covid case in Salt Lake County (vs State of Utah) ... but first we need to figure out the location of this column here
sl_covid_start_ix = covid_df_sl.columns.get_loc(sl_covid_start)
print(sl_covid_start_ix)
columns_to_drop = covid_df_sl.columns[0:61] #to start data at column for 3/13/20
covid_df_sl.drop(columns=columns_to_drop, inplace=True)

#We're going to melt again and add a column for daily new cases. 
covid_df_sl_melt = pd.melt(covid_df_sl, var_name = "Date", value_name = "Agg")

#Dates are currently stored as strings; they need to be converted to dates.
covid_df_sl_melt['Date'] = pd.to_datetime(covid_df_sl_melt['Date'])

#Now we iterate to create the "Daily" column
covid_df_sl_melt['Daily'] = covid_df_sl_melt['Agg'].diff()

#Put columns in more logical order, replace that first NaN value with an initial value, and stop with the people-floats ...
sl_reorder = ['Date', 'Daily', 'Agg']
covid_df_sl_melt = covid_df_sl_melt.reindex(columns = sl_reorder)

covid_df_sl_melt['Daily'] = covid_df_sl_melt['Daily'].fillna(1)

Daily = ['Daily']  # Replace with your desired columns
for n in Daily:
    if n in covid_df_sl_melt.columns:
        covid_df_sl_melt[n] = covid_df_sl_melt[n].astype("int")
print(covid_df_sl_melt['Date'].dtype)

#And FINALLY we graph again! 
covid_df_sl_melt = covid_df_sl_melt.set_index('Date') #This is necessary to ensure that the Date field can do double duty as the index structure.

Agg = 'Agg'
Daily = 'Daily'
fig, ax1 = plt.subplots(figsize=(12, 10)) #We're going to use this way, the matplotlib way, to have 2 plots with different scales

colorR = 'tab:red' #Baseline plot
ax1.set_xlabel('Date') #X-axis for both subplots
ax1.set_ylabel('Aggregate/Total Cases', color=colorR) #First y-axis
ax1.plot(covid_df_sl_melt.index, covid_df_sl_melt[Agg], color=colorR) #That .index is the Date, and the 'Agg' column is the y-axis. 
ax1.tick_params(axis='y', labelcolor=colorR)

ax2 = ax1.twinx()  # This is a "twin" of the prior x-axis

colorB = 'tab:blue' # ... and we don't need to "set_xlabel" again, since it's already done
ax2.set_ylabel('Daily Cases', color=colorB) #Second y-axis
ax2.bar(covid_df_sl_melt.index, covid_df_sl_melt[Daily], color=colorB) # .index is the date again, and the 'Daily' column is the y-axis
ax2.tick_params(axis='y', labelcolor=colorB)

plt.title('Aggregate and Daily Number of COVID Cases in Salt Lake County, Over Time.')
fig.tight_layout() 
ax1.figure.autofmt_xdate() # Still needed to prevent x-axis label overlap

plt.show()

#%% viz 4
'''
Create a visualization that shows a stacked bar chart of county contributions
to a given state's total cases. You may choose any state (or states).
(https://matplotlib.org/stable/gallery/lines_bars_and_markers/bar_stacked.html#sphx-glr-gallery-lines-bars-and-markers-bar-stacked-py)
The graphic should:
-Have a single column delineate a state
-Have each 'slice' or column compontent represent a county
'''

#Nevada, Idaho, Utah, Arizona, Colorado, New Mexico. We're going to start by borrowing from viz 2:
#And this data is accumulative. So the value on the last day of data collection (3/9/23) is the day to use, split out by county. 

covid_df_west = covid_df[(covid_df["Province_State"]=="Nevada") | (covid_df["Province_State"]=="Idaho") | (covid_df["Province_State"]=="Utah")| (covid_df["Province_State"]=="Arizona") | (covid_df["Province_State"]=="Colorado") | (covid_df["Province_State"]=="New Mexico")] #filtering for 6 states.
print(covid_df_west.info())

# We are going to figure out all the non-counties in each state. We've done it for Utah, and similar things might be in other states.
for n in ['Admin2']:
    xl_west = covid_df_west[n] #for some reason, the output is truncated. So I'm going to stick it in an csv file to figure out non-counties.
xl_west_df = pd.DataFrame(xl_west)
xl_west_df.to_csv('xl_west.csv', index=False)

#Great, found all the non-counties. No states had any non-counties other than "out of x" and "unassigned", but we added the ones we found to the non_counties list below.

# Now I want to eliminate things that are not counties. 
non_counties = ['Bear River','Central Utah', 'Out of NV', 'Out of ID', 'Out of UT', 'Out of AZ', 'Out of CO', 'Out of NM', 'Southeast Utah', 'Southwest Utah', 'TriCounty', 'Unassigned', 'Weber-Morgan']
for c in non_counties:
    covid_df_west = covid_df_west[(covid_df_west["Admin2"] != c)]
print(covid_df_west.info())

#A bit of renaming for my own ease:
covid_df_west['ToDate'] = covid_df_west['3/9/23'] #the last date = the maximum values to-date
covid_df_west['County'] = covid_df_west['Admin2']

#At this point, I am also going to create one more column so the counties that come out of it can be identified by state, and maybe the legend can be sorted by state too. 
States = {'Arizona':'AZ', 'Colorado':'CO', 'Idaho':'ID', 'Nevada':'NV', 'New Mexico':'NM', 'Utah':'UT'} #going to make an abbreviation column to shorten the legend text
covid_df_west['StAbrev'] = covid_df_west['Province_State'].map(States) #making the abbreviation column
covid_df_west['CountyST'] = (covid_df_west['County'] + ", " + covid_df_west['StAbrev']) #making the county, ST column for the legend

# AND I want to restrict columns for tidiness
slim_west = ['County', 'CountyST','Province_State', 'ToDate'] #FINALLY slimming down the dataframe
covid_df_west_max = covid_df_west[slim_west].copy()
print(covid_df_west_max.head())

#Time to Plot! 

num_counties=len(covid_df_west_max.index) 
#202 counties total, and it's looking like 10 colors at most are being circulated over and over in my first draft of this. That's no good, that's really bad. I am going to assign unique, random colors to each county.

#Now to generate distinct, unique random colors for each county:
colors = [np.random.rand(3,) for i in range(num_counties)]

west_stacked = covid_df_west_max.groupby(['Province_State', 'CountyST'])['ToDate'].sum().unstack(fill_value=0)
ax = west_stacked.plot(kind='bar', stacked=True, figsize=(15, 10), color=colors) #passing colors as an argument

ax.legend(title='County', loc='upper center', bbox_to_anchor=(0.5, -0.1), ncol=6, fontsize=6)
ax.set_title("Six States' Covid Totals, by County.")
ax.set_xlabel('State')
ax.tick_params(axis='x', labelrotation=0)
ax.set_ylabel('Total Cases')
ax.ticklabel_format(style = 'plain', axis ='y')
fig.tight_layout()
plt.show()

#%% extra credit (5 points)
'''
Use Seaborn to create a grouped box plot of all reported states. Each boxplot
should be a distinct state. Have the states ordered from most cases (FL) to fewest 
cases. (https://seaborn.pydata.org/examples/grouped_boxplot.html)
'''
