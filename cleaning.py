import pandas as pd 

# load data
df = pd.read_csv("Most-Recent-Cohorts-Institution.csv", low_memory=False)

print(f"Raw data shape: {df.shape}")

#keep key columns 
columns_to_keep = [
    "INSTNM",        
    "STABBR",       
    "PREDDEG",      
    "CONTROL",     
    "ADM_RATE",      
    "NPT4_PUB",      
    "NPT4_PRIV",     
    "MD_EARN_WNE_P10",  
    "GRAD_DEBT_MDN", 
    "C150_4",        
    "UGDS",          
]

df = df[columns_to_keep]

#  combine tuition 
df["AVG_NET_PRICE"] = df["NPT4_PUB"].combine_first(df["NPT4_PRIV"])
df = df.drop(columns=["NPT4_PUB", "NPT4_PRIV"])

# replace values
df.replace("PrivacySuppressed", pd.NA, inplace=True)

# changing data types
numeric_cols = [
    "ADM_RATE", "AVG_NET_PRICE", "MD_EARN_WNE_P10",
    "GRAD_DEBT_MDN", "C150_4", "UGDS"
]
df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors="coerce")

# map values 

degree_map = {
    0: "Not classified",
    1: "Certificate",
    2: "Associate's",
    3: "Bachelor's",
    4: "Graduate"
}
control_map = {
    1: "Public",
    2: "Private Nonprofit",
    3: "Private For-Profit"
}

df["PREDDEG"] = pd.to_numeric(df["PREDDEG"], errors="coerce").map(degree_map)
df["CONTROL"] = pd.to_numeric(df["CONTROL"], errors="coerce").map(control_map)

# filter to only bachlores 
df = df[df["PREDDEG"] == "Bachelor's"]

# drop missing into 
df = df.dropna(subset=["AVG_NET_PRICE", "MD_EARN_WNE_P10", "GRAD_DEBT_MDN"])

# rename for readabilty 
df.rename(columns={
    "INSTNM": "School",
    "STABBR": "State",
    "PREDDEG": "Degree_Type",
    "CONTROL": "School_Type",
    "ADM_RATE": "Admission_Rate",
    "AVG_NET_PRICE": "Avg_Net_Price",
    "MD_EARN_WNE_P10": "Median_Earnings_10yr",
    "GRAD_DEBT_MDN": "Median_Debt",
    "C150_4": "Graduation_Rate",
    "UGDS": "Enrollment_Size"
}, inplace=True)

# Add ROI column 
df["ROI"] = df["Median_Earnings_10yr"] / df["Avg_Net_Price"]

print(f"\nCleaned data shape: {df.shape}")
print(df.head())
print(df.dtypes)

# export 
df.to_csv("college_scorecard_cleaned.csv", index=False)
print("\n Saved as college_scorecard_cleaned.csv")