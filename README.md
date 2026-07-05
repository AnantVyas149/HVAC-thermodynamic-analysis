# HVAC Thermodynamic Efficiency & Power Analysis

## Project Overview
Heating, Ventilation, and Air Conditioning (HVAC) systems frequently account for up to 60% of a commercial facility's electrical footprint. Traditional systems often operate on reactive thermostat schedules, leading to blind power spikes and unquantified mechanical degradation. 

This project is a data-driven analysis of 18 months of continuous, real-world HVAC sensor telemetry (sampled at 15-minute intervals). The primary goal is to establish a baseline of operational efficiency, map peak electrical loads, and audit the actual thermodynamic work being performed by the mechanical systems.

## Core Objectives
* **Temporal Load Mapping:** Analyzing time-series data to isolate the specific hours and days responsible for peak electrical consumption, revealing baseline operational trends and opportunities for energy load-shifting.
* **Thermodynamic Auditing:** Moving beyond raw power metrics by calculating the system's thermal gradient ($\Delta T$). By correlating electrical power spikes directly with actual thermal work, the analysis differentiates between necessary energy expenditure and mechanical inefficiency.
* **Data Quality & Adaptation:** Implementing robust data pipelines to handle real-world sensor dropouts, missing network packets, and incomplete seasonal data arrays.

## Methodology
The analysis is built using Python, leveraging **Pandas** for chronological data processing and **Seaborn/Matplotlib** for high-contrast visual analytics. 

Key technical workflows include:
* **Temporal Feature Engineering:** Converting raw network timestamps into timezone-normalized, queryable chronological features (hour, day of week) to isolate specific operational windows.
* **Imputation:** Utilizing forward-fill imputation techniques to maintain chronological integrity and prevent script failure despite sensor network dropouts.
* **Thermodynamic Feature Creation:** Engineering the $\Delta T$ metric (`Supply Temperature` - `Outdoor Temperature`) to mathematically quantify mechanical heating effort.

## Key Insights
* **Seasonal Pipeline Adaptation:** Exploratory data analysis revealed an absence of summer cooling data in the raw telemetry export. The analytical pipeline was dynamically pivoted to evaluate severe winter heating loads (specifically targeting January 2020), demonstrating the necessity of adaptable scripts in real-world engineering environments.
* **Effort vs. Draw Verification:** The analysis successfully mapped the physical heating effort directly against the electrical load in a dual-axis time-series. This provided clear visual verification that the mechanical systems were operating efficiently and proportionately in response to extreme drops in ambient outdoor temperature.<img width="4170" height="1765" alt="Image" src="https://github.com/user-attachments/assets/1c0b1929-a7a2-4eeb-b9a3-77aeadf185c5" />
* **Baseload Identification:** Heatmap generation of average hourly power consumption successfully isolated baseline operational loads, highlighting exact temporal windows where intelligent scheduling could reduce overall utility expenditure.<img width="1816" height="1405" alt="Image" src="https://github.com/user-attachments/assets/b6fcb4d2-1867-442b-999f-c2a9ba574576" />
