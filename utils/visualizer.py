import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class Visualizer:
    def __init__(self, parent_frame):
        self.parent_frame = parent_frame
        
        # Use dark background for matplotlib to match modern UI
        plt.style.use('dark_background')
        self.figure, self.ax = plt.subplots(figsize=(6, 4), dpi=100)
        self.ax.set_title("Live Mood Trend (Last 10 Changes)", color='white')
        self.ax.set_xlabel("Time", color='white')
        self.ax.set_ylabel("Mood Level", color='white')
        
        # Mapping mood to numeric values for the Y-axis
        self.mood_map = {"Sad": 1, "Stressed": 2, "Neutral": 3, "Happy": 4}
        
        # Connect to tkinter widget
        self.canvas = FigureCanvasTkAgg(self.figure, master=self.parent_frame)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)
        
        # Initial plot
        self.update_graph([])
        
    def update_graph(self, history):
        self.ax.clear()
        self.ax.set_title("Live Mood Trend (Last 10 Changes)", color='white')
        
        # Format the axes appropriately 
        self.ax.set_ylim(0.5, 4.5)
        self.ax.set_yticks([1, 2, 3, 4])
        self.ax.set_yticklabels(["Sad", "Stressed", "Neutral", "Happy"], color='white')
        self.ax.tick_params(colors='white')
        for spine in self.ax.spines.values():
            spine.set_edgecolor('gray')

        if not history:
            self.ax.text(0.5, 0.5, "Waiting for initial data...", 
                         horizontalalignment='center', verticalalignment='center', 
                         transform=self.ax.transAxes, color='gray')
            self.canvas.draw()
            return
            
        # Get last 10 entries for cleaner visualization
        recent = history[-10:]
        
        # Extract X and Y arrays
        times = [entry['timestamp'].split()[1] for entry in recent] # Keep only H:M:S
        moods = [entry['mood'] for entry in recent]
        y_values = [self.mood_map[m] for m in moods]
        
        # Plot the line
        self.ax.plot(times, y_values, marker='o', color='#00ced1', linestyle='-', linewidth=2, markersize=8)
        
        # Rotate X-axis labels for readability in smaller windows
        self.figure.autofmt_xdate(rotation=30)
        
        self.figure.tight_layout()
        self.canvas.draw()
