"""
Hospital Patient Wait Time Analyzer
Dataset: Synthea Synthetic Patient Records (2011–2022)
Author: Shahna Majin
"""

import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os

# ── Load Data ──────────────────────────────────────────────────────────────
enc   = pd.read_csv('encounters.csv')
pat   = pd.read_csv('patients.csv')
proc  = pd.read_csv('procedures.csv')
pay   = pd.read_csv('payers.csv')

# ── Feature Engineering ────────────────────────────────────────────────────
enc['START'] = pd.to_datetime(enc['START'])
enc['STOP']  = pd.to_datetime(enc['STOP'])
enc['duration_mins'] = (enc['STOP'] - enc['START']).dt.total_seconds() / 60
enc['hour']        = enc['START'].dt.hour
enc['day_of_week'] = enc['START'].dt.day_name()
enc['year']        = enc['START'].dt.year
enc['month']       = enc['START'].dt.month

proc['START'] = pd.to_datetime(proc['START'])
proc['STOP']  = pd.to_datetime(proc['STOP'])
proc['proc_duration_mins'] = (proc['STOP'] - proc['START']).dt.total_seconds() / 60

# Merge payer names
enc = enc.merge(pay[['Id','NAME']], left_on='PAYER', right_on='Id', how='left')
enc.rename(columns={'NAME':'PAYER_NAME'}, inplace=True)

# ── Key Insights ───────────────────────────────────────────────────────────
print("=" * 55)
print("HOSPITAL PATIENT ANALYTICS — KEY FINDINGS")
print("=" * 55)

print(f"\nTotal Encounters  : {enc.shape[0]:,}")
print(f"Unique Patients   : {enc['PATIENT'].nunique():,}")
print(f"Date Range        : {enc['START'].min().date()} → {enc['START'].max().date()}")
print(f"Avg Visit Duration: {enc['duration_mins'].mean():.0f} mins\n")

print("Avg Duration by Type (mins):")
print(enc.groupby('ENCOUNTERCLASS')['duration_mins'].mean()
        .sort_values(ascending=False).round(1).to_string())

print("\nBusiest Hours (Top 5):")
print(enc.groupby('hour').size().sort_values(ascending=False)
        .head(5).to_string())

print("\nDay-of-Week Patient Volume:")
dow_order = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
print(enc.groupby('day_of_week').size().reindex(dow_order).to_string())

# ── Save cleaned CSV ───────────────────────────────────────────────────────
enc.to_csv('cleaned_encounters.csv', index=False)
print("\nCleaned data saved to cleaned_encounters.csv")
