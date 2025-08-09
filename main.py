"""
Fuzzy Student System 2 - Main Logic Module
Contains all fuzzy logic definitions, rules, and performance evaluation functions
"""

import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

class FuzzyStudentSystem:
    """
    Fuzzy logic system for evaluating student performance based on:
    - Attendance (%)
    - Assignments (%)
    - Exam Score (%)
    """
    
    def __init__(self):
        """Initialize the fuzzy control system with inputs, outputs, and rules"""
        self._setup_variables()
        self._setup_membership_functions()
        self._setup_rules()
        self._create_control_system()
    
    def _setup_variables(self):
        """Define fuzzy variables for inputs and output"""
        # Input variables
        self.attendance = ctrl.Antecedent(np.arange(0, 101, 1), 'attendance')
        self.assignments = ctrl.Antecedent(np.arange(0, 101, 1), 'assignments')
        self.exam = ctrl.Antecedent(np.arange(0, 101, 1), 'exam')
        
        # Output variable
        self.performance = ctrl.Consequent(np.arange(0, 101, 1), 'performance')
    
    def _setup_membership_functions(self):
        """Define triangular membership functions for all variables"""
        # Attendance membership functions
        self.attendance['low'] = fuzz.trimf(self.attendance.universe, [0, 0, 50])
        self.attendance['medium'] = fuzz.trimf(self.attendance.universe, [30, 60, 90])
        self.attendance['high'] = fuzz.trimf(self.attendance.universe, [60, 100, 100])
        
        # Assignments membership functions
        self.assignments['low'] = fuzz.trimf(self.assignments.universe, [0, 0, 50])
        self.assignments['medium'] = fuzz.trimf(self.assignments.universe, [30, 60, 90])
        self.assignments['high'] = fuzz.trimf(self.assignments.universe, [60, 100, 100])
        
        # exam membership functions
        self.exam['low'] = fuzz.trimf(self.exam.universe, [0, 0, 50])
        self.exam['medium'] = fuzz.trimf(self.exam.universe, [30, 60, 90])
        self.exam['high'] = fuzz.trimf(self.exam.universe, [60, 100, 100])
        
        # Performance membership functions
        self.performance['low'] = fuzz.trimf(self.performance.universe, [0, 0, 40])
        self.performance['medium'] = fuzz.trimf(self.performance.universe, [30, 60, 80])
        self.performance['high'] = fuzz.trimf(self.performance.universe, [60, 100, 100])
    
    def _setup_rules(self):
        """Define fuzzy rules for performance evaluation"""
        rules = []
        
        # High performance rules
        rules.append(ctrl.Rule(
            self.attendance['high'] & self.assignments['high'] & self.exam['high'],
            self.performance['high']
        ))
        
        # Medium performance rules
        rules.append(ctrl.Rule(
            self.attendance['medium'] & self.assignments['medium'],
            self.performance['medium']
        ))
        
        rules.append(ctrl.Rule(
            self.attendance['medium'] | self.assignments['medium'] | self.exam['medium'],
            self.performance['medium']
        ))
        
        # Low performance rules
        rules.append(ctrl.Rule(
            self.attendance['low'] | self.assignments['low'] | self.exam['low'],
            self.performance['low']
        ))
        
        # Additional nuanced rules for better accuracy
        rules.append(ctrl.Rule(
            self.attendance['high'] & self.assignments['low'] & self.exam['medium'],
            self.performance['medium']
        ))
        
        rules.append(ctrl.Rule(
            self.attendance['low'] & self.assignments['high'] & self.exam['high'],
            self.performance['medium']
        ))
        
        rules.append(ctrl.Rule(
            self.attendance['high'] & self.assignments['high'] & self.exam['medium'],
            self.performance['high']
        ))
        
        rules.append(ctrl.Rule(
            self.attendance['low'] & self.assignments['low'] & self.exam['low'],
            self.performance['low']
        ))
        
        self.rules = rules
    
    def _create_control_system(self):
        """Create the fuzzy control system"""
        self.control_system = ctrl.ControlSystem(self.rules)
        self.simulation = ctrl.ControlSystemSimulation(self.control_system)
    
    def evaluate_performance(self, attendance, assignments, exam):
        """
        Evaluate student performance based on fuzzy logic
        
        Args:
            attendance (float): Attendance percentage (0-100)
            assignments (float): Assignments percentage (0-100)
            exam (float): Exam percentage (0-100)
        
        Returns:
            tuple: (performance_score, performance_label, simulation)
        """
        try:
            # Set inputs
            self.simulation.input['attendance'] = attendance
            self.simulation.input['assignments'] = assignments
            self.simulation.input['exam'] = exam
            
            # Compute
            self.simulation.compute()
            
            # Get performance score
            performance_score = self.simulation.output['performance']
            
            # Determine performance label
            if performance_score < 40:
                performance_label = "Low"
            elif performance_score < 70:
                performance_label = "Medium"
            else:
                performance_label = "High"
            
            return performance_score, performance_label, self.simulation
            
        except Exception as e:
            raise ValueError(f"Error in fuzzy evaluation: {str(e)}")
    
    def get_membership_functions(self):
        """Return membership functions for visualization"""
        return {
            'attendance': {
                'low': self.attendance['low'].mf,
                'medium': self.attendance['medium'].mf,
                'high': self.attendance['high'].mf
            },
            'assignments': {
                'low': self.assignments['low'].mf,
                'medium': self.assignments['medium'].mf,
                'high': self.assignments['high'].mf
            },
            'exam': {
                'low': self.exam['low'].mf,
                'medium': self.exam['medium'].mf,
                'high': self.exam['high'].mf
            },
            'performance': {
                'low': self.performance['low'].mf,
                'medium': self.performance['medium'].mf,
                'high': self.performance['high'].mf
            }
        }


# Example usage
if __name__ == "__main__":
    system = FuzzyStudentSystem()
    score, label, sim = system.evaluate_performance(85, 90, 75)
    print(f"Performance Score: {score:.2f}")
    print(f"Performance Label: {label}")
