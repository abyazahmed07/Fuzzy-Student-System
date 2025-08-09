"""
Fuzzy Student System 2 - GUI Module
Handles all UI elements using Tkinter and displays results with matplotlib
"""

import tkinter as tk
from tkinter import ttk
import matplotlib
matplotlib.use('TkAgg')
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
import skfuzzy as fuzz          # ← ADD THIS LINE
from main import FuzzyStudentSystem

class FuzzyStudentGUI:
    """Main GUI class for the Fuzzy Student System"""
    
    def __init__(self, root):
        """Initialize the GUI"""
        self.root = root
        self.root.title("Fuzzy Student System 2")
        self.root.geometry("800x700")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize fuzzy system
        self.fuzzy_system = FuzzyStudentSystem()
        
        # Create GUI elements
        self._create_widgets()
        self._layout_widgets()
        
    def _create_widgets(self):
        """Create all GUI widgets"""
        # Title
        self.title_label = tk.Label(
            self.root, 
            text="Fuzzy Student Performance Evaluation", 
            font=('Arial', 20, 'bold'),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        
        # Input frame
        self.input_frame = ttk.LabelFrame(
            self.root, 
            text="Input Parameters", 
            padding=10
        )
        
        # Attendance slider
        self.attendance_label = tk.Label(
            self.input_frame, 
            text="Attendance (%):",
            font=('Arial', 12)
        )
        self.attendance_slider = ttk.Scale(
            self.input_frame,
            from_=0,
            to=100,
            orient=tk.HORIZONTAL,
            length=300,
            command=self._update_attendance_value
        )
        self.attendance_value = tk.Label(
            self.input_frame,
            text="50",
            font=('Arial', 12, 'bold'),
            width=5
        )
        
        # Assignments slider
        self.assignments_label = tk.Label(
            self.input_frame,
            text="Assignments (%):",
            font=('Arial', 12)
        )
        self.assignments_slider = ttk.Scale(
            self.input_frame,
            from_=0,
            to=100,
            orient=tk.HORIZONTAL,
            length=300,
            command=self._update_assignments_value
        )
        self.assignments_value = tk.Label(
            self.input_frame,
            text="50",
            font=('Arial', 12, 'bold'),
            width=5
        )
        
        # exam slider
        self.exam_label = tk.Label(
            self.input_frame,
            text="Exam (%):",
            font=('Arial', 12)
        )
        self.exam_slider = ttk.Scale(
            self.input_frame,
            from_=0,
            to=100,
            orient=tk.HORIZONTAL,
            length=300,
            command=self._update_exam_value
        )
        self.exam_value = tk.Label(
            self.input_frame,
            text="50",
            font=('Arial', 12, 'bold'),
            width=5
        )
        
        # Evaluate button
        self.evaluate_button = ttk.Button(
            self.root,
            text="Evaluate Performance",
            command=self._evaluate_performance,
            style='Accent.TButton'
        )
        
        # Results frame
        self.results_frame = ttk.LabelFrame(
            self.root,
            text="Results",
            padding=10
        )
        
        # Performance label
        self.performance_label = tk.Label(
            self.results_frame,
            text="Performance: Not evaluated",
            font=('Arial', 16, 'bold'),
            fg='#2c3e50'
        )
        
        # Score label
        self.score_label = tk.Label(
            self.results_frame,
            text="Score: --",
            font=('Arial', 14)
        )
        
        # Matplotlib figure for fuzzy output
        self.fig = Figure(figsize=(8, 4), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.results_frame)
        
    def _layout_widgets(self):
        """Layout all widgets in the window"""
        # Title
        self.title_label.pack(pady=20)
        
        # Input frame
        self.input_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Attendance
        self.attendance_label.grid(row=0, column=0, sticky=tk.W, pady=5)
        self.attendance_slider.grid(row=0, column=1, padx=10)
        self.attendance_value.grid(row=0, column=2)
        
        # Assignments
        self.assignments_label.grid(row=1, column=0, sticky=tk.W, pady=5)
        self.assignments_slider.grid(row=1, column=1, padx=10)
        self.assignments_value.grid(row=1, column=2)
        
        # Exam
        self.exam_label.grid(row=2, column=0, sticky=tk.W, pady=5)
        self.exam_slider.grid(row=2, column=1, padx=10)
        self.exam_value.grid(row=2, column=2)
        
        # Evaluate button
        self.evaluate_button.pack(pady=15)
        
        # Results frame
        self.results_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Performance labels
        self.performance_label.pack(pady=5)
        self.score_label.pack(pady=5)
        
        # Matplotlib canvas
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, pady=10)
        
    def _update_attendance_value(self, value):
        """Update attendance value label"""
        self.attendance_value.config(text=f"{float(value):.0f}")
        
    def _update_assignments_value(self, value):
        """Update assignments value label"""
        self.assignments_value.config(text=f"{float(value):.0f}")
        
    def _update_exam_value(self, value):
        """Update exam value label"""
        self.exam_value.config(text=f"{float(value):.0f}")
        
    def _evaluate_performance(self):
        """Evaluate student performance using fuzzy logic"""
        try:
            # Get input values
            attendance = float(self.attendance_slider.get())
            assignments = float(self.assignments_slider.get())
            exam = float(self.exam_slider.get())
            
            # Evaluate using fuzzy system
            score, label, simulation = self.fuzzy_system.evaluate_performance(
                attendance, assignments, exam
            )
            
            # Update labels
            self.performance_label.config(
                text=f"Performance: {label}",
                fg=self._get_color_for_performance(label)
            )
            self.score_label.config(text=f"Score: {score:.2f}/100")
            
            # Update plot
            self._update_plot(simulation)
            
        except Exception as e:
            self.performance_label.config(text=f"Error: {str(e)}", fg='red')
            self.score_label.config(text="Score: --")
            
    def _get_color_for_performance(self, label):
        """Get color based on performance label"""
        colors = {
            'Low': '#e74c3c',
            'Medium': '#f39c12',
            'High': '#27ae60'
        }
        return colors.get(label, '#2c3e50')
    
    def _update_plot(self, simulation):
        """Update the matplotlib plot with fuzzy output"""
        self.fig.clear()
        
        # Create subplots
        ax = self.fig.add_subplot(111)
        
        # Get performance output
        # Fix: simulation.ctrl.consequents is a generator, convert to list first
        performance = list(simulation.ctrl.consequents)[0]
        
        # Plot membership functions
        x = np.linspace(0, 100, 1000)
        
        # Plot low membership
        low_mf = fuzz.trimf(x, [0, 0, 40])
        ax.plot(x, low_mf, 'r', linewidth=2, label='Low')
        
        # Plot medium membership
        medium_mf = fuzz.trimf(x, [30, 60, 80])
        ax.plot(x, medium_mf, 'y', linewidth=2, label='Medium')
        
        # Plot high membership
        high_mf = fuzz.trimf(x, [60, 100, 100])
        ax.plot(x, high_mf, 'g', linewidth=2, label='High')
        
        # Plot the actual output
        output_value = simulation.output['performance']
        ax.axvline(x=output_value, color='b', linestyle='--', linewidth=2, label=f'Output: {output_value:.1f}')
        
        # Fill the area under the curve
        low_activation = fuzz.interp_membership(x, low_mf, output_value)
        medium_activation = fuzz.interp_membership(x, medium_mf, output_value)
        high_activation = fuzz.interp_membership(x, high_mf, output_value)
        
        ax.fill_between(x, 0, low_mf, alpha=0.3, color='red')
        ax.fill_between(x, 0, medium_mf, alpha=0.3, color='yellow')
        ax.fill_between(x, 0, high_mf, alpha=0.3, color='green')
        
        # Customize plot
        ax.set_xlabel('Performance Score')
        ax.set_ylabel('Membership Degree')
        ax.set_title('Fuzzy Performance Evaluation')
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        # Redraw canvas
        self.canvas.draw()


def main():
    """Main function to run the GUI application"""
    root = tk.Tk()
    app = FuzzyStudentGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
