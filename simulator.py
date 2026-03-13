import os

class StaticTaskScheduler:
    """Implements a static task scheduler for MIPS cores."""
    def __init__(self, cores):
        self.cores = cores # List of MIPS cores
        self.task_allocation = {}  # Track which tasks are allocated to which cores

    def schedule_tasks(self, tasks, policy="round_robin"):
        self.task_allocation = {}  # Reset task allocation

        if policy == "round_robin":
            for i, task in enumerate(tasks): 
                core = self.cores[i % len(self.cores)] # Assign tasks in a round-robin manner using modulus operator
                core.load_instructions(task) # Load instructions into the core
                if core.core_id not in self.task_allocation:
                    self.task_allocation[core.core_id] = []
                self.task_allocation[core.core_id].append(f"Task {i + 1}")

        elif policy == "shortest_job_first":
            sorted_tasks = sorted(enumerate(tasks), key=lambda x: len(x[1])) # Sort tasks by length (number of instructions)
            for i, (task_index, task) in enumerate(sorted_tasks):
                core = self.cores[i % len(self.cores)] # Assign tasks to cores based on sorted order
                core.load_instructions(task) # Load instructions into the core
                if core.core_id not in self.task_allocation:
                    self.task_allocation[core.core_id] = [] 
                self.task_allocation[core.core_id].append(f"Task {task_index + 1}")

        elif policy == "first_come_first_served":
            for i, task in enumerate(tasks): # Assign tasks in the order they are received
                core = self.cores[i % len(self.cores)]  
                core.load_instructions(task) # Load instructions into the core
                if core.core_id not in self.task_allocation:
                    self.task_allocation[core.core_id] = []
                self.task_allocation[core.core_id].append(f"Task {i + 1}")

        else:
            raise ValueError("Unsupported scheduling policy")

    def execute_all(self):
        """Execute all tasks on all cores."""
        import time
        start_time = time.time()  # Start time
        
        for core in self.cores:
            if core.instructions: # Check if core has instructions to execute
                core.execute()
            else:
                # Simulate idle time if no instructions are assigned
                core.total_time += time.time() - start_time

        # Update total simulation time for each core
        for core in self.cores:
            core.total_time += time.time() - start_time
    
    def calculate_total_execution_time(self):
        """Calculate the total execution time of all cores."""
        total_time=sum(core.execution_time for core in self.cores)
        return total_time

    def calculate_average_execution_time(self):
        """Calculate the average execution time of all cores."""
        total_time = sum(core.execution_time for core in self.cores)
        return total_time / len(self.cores)

    def calculate_average_throughput(self, total_tasks):
        """Calculate the average throughput of the scheduler."""
        total_time = sum(core.execution_time for core in self.cores)
        if total_time > 0:
            return total_tasks / total_time
        return 0  


def load_mips_programs(directory):
    tasks = []

    for filename in os.listdir(directory):
        if filename.endswith(".txt"):  
            filepath = os.path.join(directory, filename)
            with open(filepath, "r") as file:
                instructions = file.readlines()
                tasks.append([instr.strip() for instr in instructions if instr.strip()])  # Remove empty lines

    return tasks


def reset_cores(cores):
    for core in cores:
        core.program_counter = 0
        core.registers = [0] * 32
        core.memory = {}
        core.instructions = []
        core.clock_cycles = 0
        core.execution_time = 0
        core.total_time = 0
        core.completed = False