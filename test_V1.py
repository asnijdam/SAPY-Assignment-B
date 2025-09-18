# -*- coding: utf-8 -*-
"""
Created on Thu Sep 18 13:19:28 2025

@author: Anne Nijdam 
"""

#Taks 2: Import the data into Python with pandas.
#[Note: Open the original data file outside of Python (e.g., in Excel) to check how missing
#values are encoded, and if other values might not be recognized as numeric. If the reported
#value (column “Value”) is below the data resolution (e.g., < x), you can set it to this
#minimum value (i.e., x)

import pandas as pd 

df = pd.read_excel('SH_STA_MORT.xlsx')