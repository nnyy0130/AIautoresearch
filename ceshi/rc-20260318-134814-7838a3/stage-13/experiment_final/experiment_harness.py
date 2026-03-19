"""
Experiment harness for tracking metrics and time budget
"""

import numpy as np
import time

class ExperimentHarness:
    """Harness for experimental metric tracking with time guard"""
    
    def __init__(self, time_budget=300):
        self.time_budget = time_budget
        self.start_time = None
        self.metrics_collected = {}
        self.budget_remaining = time_budget
        
    def start(self):
        """Start the experiment timing"""
        self.start_time = time.time()
        
    def should_stop(self):
        """Check if budget is exhausted (80% threshold)"""
        elapsed = (time.time() - self.start_time) if self.start_time else 0
        return elapsed > self.time_budget * 0.8
        
    def check_value(self, value, metric_name):
        """Validate metric value within expected bounds"""
        valid_bounds = {
            'primary_metric': (0.0, 1.0),
            'accuracy': (0.0, 1.0),
            'response_time_ms': (50, 2000),
            'user_satisfaction': (1, 5)
        }
        
        if metric_name in valid_bounds:
            min_val, max_val = valid_bounds[metric_name]
            return min_val <= value <= max_val
        
    def report_metric(self, metric_name, value):
        """Record metric value for statistical analysis"""
        if metric_name not in self.metrics_collected:
            self.metrics_collected[metric_name] = []
        
        self.metrics_collected[metric_name].append(value)
        
    def finalize(self):
        """Finalize experiment with summary statistics"""
        print("EXPERIMENT_COMPLETE")
        for metric, values in self.metrics_collected.items():
            if len(values) > 0:
                mean = np.mean(values)
                std = np.std(values)
                print(f"METRIC_SUMMARY: {metric} mean={mean:.4f} std={std:.4f}")

    # Time guard for budget tracking
    def check_time_budget(self):
        """Check remaining time budget"""
        elapsed = (time.time() - self.start_time) if self.start_time else 0
        return self.budget_remaining - elapsed