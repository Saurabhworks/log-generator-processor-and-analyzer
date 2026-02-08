#!/usr/bin/env python3
import pandas as pd
import random
import logging

import string 
import numpy as np
import matplotlib.pyplot as plt

def generate_log_entry():
    """
    Generates a random log entry with a timestamp, log level, action, and user.
    """

    timestamp = pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S")
    log_level = random.choice(["INFO", "DEBUG", "ERROR", "WARNING"])
    action = random.choice(["login", "logout", "Data Request", "File Upload", "Download", "ERROR"])
    user = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6)) #random 6 character user id with uppercase letters and digits

    return f"{timestamp} - {log_level} - {action} - User: {user}"

# Function to write logs to a file
def write_logs_to_file(log_filename, num_entries=100):
    """
    Write a specified number of random log entries to the given file.
    """
    try:
        with open(log_filename, 'w') as file:
            for _ in range(num_entries):
                log = generate_log_entry()
                file.write(log + "\n")
        print(f"Logs have been successfully written to the file {log_filename}")
    except Exception as e:
        logging.error(f"Error in write_logs_to_file: {e}")
        print("An error occurred while writing logs to file.")

# Function to read the log file and process it.
def load_and_process_logs(log_filename='generated_logs.txt'):
    """
    Load the log file into a pandas DataFrame and process it for analysis.
    """
    try:
        # Read the log file into a DataFrame
        df = pd.read_csv(log_filename, sep=" - ", header=None, names=['Timestamp', 'Log Level', 'Action', 'User'], engine='python')

        # Clean and train spaces around the Timestamp
        df['Timestamp'] = df["Timestamp"].str.strip()

        # Convert Timestamp to datetime
        df['Timestamp'] = pd.to_datetime(df['Timestamp'], errors='coerce')

        # Drop rows with invalid timestamps
        df = df.dropna(subset=['Timestamp'])

        if df.empty:
            print("No valid log entries found after processing.")
        else:
            print("Data after timestamp conversion and cleaning:")
            print(df.head()) #Show the data after cleaning

        # Set the Timestamp column as the index for time-based analysis
        df.set_index('Timestamp', inplace=True)
        return df
    except Exception as e:
        print(f'Error in load_and_process_logs: {e}')
        return None
    
    
# Function to perform basic statistical analysis using pandas and numpy
def analyze_data(df):
    """
    Performs the basic analysis, such as counting log levels and actions, and computing basic statistics such as
    """

    try:
        if df is None or df.empty:
            print("No data available for analysis.")
            return None, None
        
        # count the occurence of each log level
        log_level_counts = df['Log_Level'].value_counts()

        #Count the Occuences of each action
        action_counts = df['Action'].value_counts()

        log_count = len(df) # Total number of logs
        unique_users = df['User'].nunique() # Number of unique users
        logs_per_day = df.resample('D').size() # Number of logs per day

        # Averages of action per day
        avg_logs_per_day = logs_per_day.mean()

        #Max logs per day
        max_logs_per_day = logs_per_day.max()

        #Display summary statistics
        print('\nLog Level Counts\n',log_level_counts)
        print('\nAction Counts\n',action_counts)
        print('\nTotal Number of logs:', log_count)
        print('\nNumber of Unique Users:', unique_users)
        print('\nLogs per Day:\n', logs_per_day)
        print('\nAverage Logs per Day:', avg_logs_per_day)
        print('\nMax Logs per Day:', max_logs_per_day)

        #Create a dictionary to return the analysis results
        starts = {
            "Log Level Counts": log_level_counts,
            "Action Counts": action_counts,
            "log_count": log_count,
            "unique_users": unique_users,
            "average_logs_per_day": avg_logs_per_day,
            "Max_logs_per_day": max_logs_per_day
        }

        return starts
    except Exception as e:
        print(f"Error analyzing data: {e}")
        return None
    
# Function to visualize trends over time using Matplotlib
def visualize_trends(df):
    """
    Visualises log frequency trends over time using Matplotlib.
    """

    try:
        # Resample data to get the number of logs per day
        logs_by_day = df.resample('D').size()

        # Plotting log frequency over time using Matplotlib
        plt.figure(figsize=(10,5))
        plt.plot(logs_by_day.index, logs_by_day.values, marker='o', linestyle='-', color='b')

        plt.title('Log Frequency Over Time')
        plt.xlabel('Date')
        plt.ylabel('Number of Logs')
        plt.xticks(rotation=45)
        plt.grid(True)

        # Show the plot
        plt.tight_layout()
        plt.savefig('log_trends.png')
        plt.close()
        print("Log trends have been visualized and saved to log_trends.png")
    except Exception as e:
        print(f"Error visualizing trends: {e}")

log_filename = 'generated_logs.txt' #Assumed that this file exists

#Step 1: Write random logs to the file
write_logs_to_file(log_filename, num_entries=200)

# Step 2: Load and process the logs from the file
df_logs = load_and_process_logs(log_filename)

# Step 3: Perform basic analysis on the log data
if df_logs is not None:
    stats = analyze_data(df_logs)

    # Step 4: Visualize trends over time
    visualize_trends(df_logs)