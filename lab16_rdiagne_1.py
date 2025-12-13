#Name:Rokhaya Diagne
#Date:12/12/2025
#The program reads monthly Ohio Unemployment Rate data from a CSV file, processes  the data 
# and then plots the results as a graph using Matplotlib.
from pathlib import Path
import csv
import matplotlib.pyplot as plt
from datetime import datetime


def main():
    """Plots data from OHUR.csv and displays graph"""
    path = Path('OHUR.csv')
    lines = path.read_text(encoding='utf-8').splitlines()

    reader = csv.reader(lines)
    header_row = next(reader)

    dates = []
    ohur = []

    append_data(reader, dates, ohur)
    display_graph(dates, ohur)


def append_data(reader, dates: list, ohur: list):
    """Appends valid date and rate data from the reader to the lists, handling errors."""
    for row in reader:
        try:
            current_date = datetime.strptime(row[0], '%Y-%m-%d')
            rate = float(row[1])
        except ValueError as e:
            return None
        else:
            dates.append(current_date)
            ohur.append(rate)


def display_graph(dates: list, ohur: list):
    """Displays and labels graph """

    plt.style.use('ggplot')
    figure, graph = plt.subplots()
    graph.plot(dates, ohur, color='Blue') 
    graph.grid(True)
    graph.set_title('Ohio Unemployment (by Month): 1976 - 2022', fontsize=18)
    graph.set_ylabel('Unemp Rate', fontsize=16, color='black')
    graph.set_xlabel('Date', fontsize=16, color='black')
    plt.show()



if __name__ == '__main__':
    main()