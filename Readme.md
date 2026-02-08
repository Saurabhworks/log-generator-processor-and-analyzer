Random Log Generator & Analyzer
Overview

This Python project simulates server log data generation, processes and analyzes logs using Pandas and NumPy, and visualizes trends with Matplotlib. It can be used to test logging systems, perform log analysis, and visualize user activity over time.

Skills Demonstrated: Python scripting, data processing, statistical analysis, data visualization, and error handling.

Features

Random Log Generation
Generates logs with timestamp, log level (INFO, DEBUG, ERROR, WARNING), user actions, and random user IDs. Supports configurable number of entries.

Data Processing
Reads logs into a Pandas DataFrame, cleans timestamps, handles invalid entries, and sets timestamps for time-based analysis.

Data Analysis
Counts log levels, user actions, unique users, and logs per day. Computes averages and maximum logs per day.

Visualization
Plots log frequency trends over time and saves as log_trends.png.

Error Handling
Logs errors during generation, file writing, and analysis to log_generator_errors.log.

Technologies

Python 3

Pandas – Data processing

NumPy – Numerical operations

Matplotlib – Visualization

Logging Module – Error tracking
