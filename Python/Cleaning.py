import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("bank-full.csv", sep=";")
df.head()
df.shape
df.columns
df.info()
df.isnull().sum()
df['y'].value_counts()
df['conversion'] = df['y'].map({'yes':1,'no':0})
df[['y','conversion']].head()

#Overall Conversion Rate
conversion_rate = df['conversion'].mean()*100
print("Overall Conversion Rate:", conversion_rate)

#basic Dataset Understanding
df['age'].describe()
df['job'].value_counts()
df['contact'].value_counts()

#funnel Metrics
total_contacts = len(df)
print(total_contacts)

reached_customers = df[df['contact'] != 'unknown']
stage2 = len(reached_customers)

print(stage2)

engaged_leads = df[df['duration'] > 120]
stage3 = len(engaged_leads)

print(stage3)

converted_customers = df[df['conversion'] == 1]
stage4 = len(converted_customers)

print(stage4)

funnel = pd.DataFrame({
    "Stage": [
        "Total Contacts",
        "Reached Customers",
        "Engaged Leads",
        "Converted Customers"
    ],
    "Count": [
        total_contacts,
        stage2,
        stage3,
        stage4
    ]
})

print(funnel)

funnel["Conversion %"] = funnel["Count"] / funnel["Count"].iloc[0] * 100

print(funnel)


funnel.to_csv("marketing_funnel.csv", index=False)
df.to_csv("cleaned_bank_marketing.csv", index=False)

#Building performance matrix for BI
#Convrsion by Contact Channel
channel_conversion = df.groupby('contact')['conversion'].mean()*100
channel_conversion = channel_conversion.reset_index()
channel_conversion.columns = ['contact','conversion_rate']

print(channel_conversion)
channel_conversion.to_csv("conversion_by_channel.csv", index=False)

#Conversion by Month
month_conversion = df.groupby('month')['conversion'].mean()*100
month_conversion = month_conversion.reset_index()
month_conversion.columns = ['month','conversion_rate']

print(month_conversion)
month_conversion.to_csv("conversion_by_month.csv", index=False)

#Conversion by Job Segment
job_conversion = df.groupby('job')['conversion'].mean()*100
job_conversion = job_conversion.reset_index()
job_conversion.columns = ['job','conversion_rate']

print(job_conversion)
job_conversion.to_csv("conversion_by_job.csv", index=False)

#Campaign Effectiveness
campaign_conversion = df.groupby('campaign')['conversion'].mean()*100
campaign_conversion = campaign_conversion.reset_index()
campaign_conversion.columns = ['campaign','conversion_rate']

print(campaign_conversion)
campaign_conversion.to_csv("campaign_effectiveness.csv", index=False)