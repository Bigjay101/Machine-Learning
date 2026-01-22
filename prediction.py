import pandas as pd
import numpy as np
import sklearn as skl
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncoder
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Gaming_Hours_vs_Performance_1000_Rows.csv")