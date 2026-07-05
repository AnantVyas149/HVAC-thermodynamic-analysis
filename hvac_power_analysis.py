import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
 
df = pd.read_csv(r"D:\Python\Project-2(HVAC)\HVAC_NE_EC_19-21.csv",sep=';')

df['Timestamp'] = pd.to_datetime(df['Timestamp'],utc=True).dt.tz_localize(None)

df['hour'] = df['Timestamp'].dt.hour
df['days_of_week'] = df['Timestamp'].dt.day_name()

df = df.sort_values('Timestamp')

df.ffill(inplace=True)

print(f"Data ready. Rows: {df.shape[0]}, Start: {df['Timestamp'].min().date()}, End: {df['Timestamp'].max().date()}")


### peak energy consumption

energy_pivot = df.pivot_table(
    values='Power',
    index='days_of_week',
    columns='hour',
    aggfunc='mean'
)
# print(energy_pivot.mean())

days_order= ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
energy_pivot = energy_pivot.reindex(days_order)

### heat map
sns.heatmap(energy_pivot,cmap='YlOrRd',linewidths=.5,annot=False)
plt.title('Average Hourly HVAC Power Consumption by Day')
plt.xlabel('Hour of the Day (0-23)')
plt.ylabel('Days of the Week')
plt.tight_layout()
plt.show()

### Thermodynamic efficiency
df['Temperature_gradient'] = df['T_Outdoor'] - df['T_Supply']

## 1 week snapshot
week_data = df[
    (df['Timestamp'].dt.year == 2020) & 
    (df['Timestamp'].dt.month == 1) & 
    (df['Timestamp'].dt.day >= 1) & 
    (df['Timestamp'].dt.day <= 7)
]

# print(week_data.head())
# print(f"Rows found for July 2020: {len(week_data)}")

fig,ax1 = plt.subplots(figsize = (14,6))

## temperature gradient of left axis
color = 'tab:red'
ax1.set_xlabel('Date')
ax1.set_ylabel('Temp Gradient (°C) [Outdoor - Supply]', color=color)
sns.lineplot(week_data,x='Timestamp',y='Temperature_gradient',color=color,ax=ax1,alpha=0.7)
ax1.tick_params(axis='y',labelcolor = color)

## twin axis plot to plot power on right side

ax2 = ax1.twinx()
color = 'tab:blue'
ax2.set_ylabel('Power Draw',color=color)
sns.lineplot(data=week_data,x='Timestamp',y='Power',color =color,ax=ax2,alpha=0.7)
ax2.tick_params(axis='y',labelcolor=color)

plt.title('Colling Demand vs Power Draw (1-week snapshot:July:2020)')
fig.tight_layout()
plt.show()