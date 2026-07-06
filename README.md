# Hospital Patient Analytics Dashboard

**Stack:** Python | Pandas | Seaborn | SQL | Power BI  
**Dataset:** Synthea Synthetic EHR Records | 27,891 encounters | 2011–2022

## Project Overview
Analyzed synthetic hospital patient encounter data to uncover visit patterns,
department bottlenecks, peak hours, and insurance cost gaps.

## Key Findings
- **27,891** total patient encounters across **6 encounter types**
- **Inpatient** visits had the highest avg duration: **2,210 mins (~37 hrs)**
- **Emergency** avg visit: **92 mins** | UrgentCare: **15 mins**
- **Peak hour:** 9AM–11AM had the highest patient arrival volume
- **Mondays and Tuesdays** were the busiest days of the week
- Significant gap between total claim cost and payer coverage across insurers

## Files
| File | Description |
|------|-------------|
| `analysis.py` | Python EDA and visualization script |
| `queries.sql` | SQL analytics queries |
| `cleaned_encounters.csv` | Feature-engineered dataset |
| `dashboard.png` | Multi-panel analytics dashboard |

## How to Run
```bash
pip install pandas matplotlib seaborn
python analysis.py
```

## Dashboard Preview
![Dashboard](dashboard.png)

## Resume Bullet
> Analyzed 27,891 synthetic hospital patient records (2011–2022) using Python and SQL;
> built a multi-panel analytics dashboard revealing peak-hour patterns (9–11AM),
> inpatient bottlenecks averaging 37hrs, and a $2,000+ insurance coverage gap across payers.
