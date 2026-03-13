from core import MIPScoreSimulator
from simulator import StaticTaskScheduler, load_mips_programs, reset_cores

def print_policy_results(policy_name, scheduler, cores, total_tasks): 
    print(f"\nScheduling using {policy_name} Policy")
    
    scheduler.execute_all()

    # Display task allocation
    print(f"\nTask Allocation ({policy_name}):",end="\n")
    for core_id, assigned_tasks in scheduler.task_allocation.items():
        print(f"Core {core_id} -> {', '.join(assigned_tasks)}")

    # Print results for each core
    for core in cores:
        metrics = core.get_metrics() # Get metrics for the core
        print(f"Core {metrics['core_id']}: Clock Cycles = {metrics['clock_cycles']}, "
              f"Execution Time = {metrics['execution_time']:.2f} seconds, "
              f"Idle Time = {metrics['idle_time']:.2f} seconds, "
              f"CPU Utilization = {metrics['cpu_utilization']:.2f}%")

    
    total_execution_time = scheduler.calculate_total_execution_time() # Calculate total execution time for the policy
    avg_execution_time = scheduler.calculate_average_execution_time() # Calculate average execution time for the policy
    avg_throughput = scheduler.calculate_average_throughput(total_tasks) # Calculate average throughput for the policy
    print(f"\nTotal Execution Time ({policy_name}): {total_execution_time:.2f} seconds")
    print(f"Average Execution Time ({policy_name}): {avg_execution_time:.2f} seconds")
    print(f"Average Throughput ({policy_name}): {avg_throughput:.2f} tasks/second",end="\n")
    

def main():
    core1 = MIPScoreSimulator(core_id=1, clock_period=0.01) # Core 1 with 10ms clock period
    core2 = MIPScoreSimulator(core_id=2, clock_period=0.02) # Core 2 with 20ms clock period
    core3 = MIPScoreSimulator(core_id=3, clock_period=0.03) # Core 3 with 30ms clock period

    cores = [core1, core2, core3]

    # Load MIPS programs from the "mips_programs" directory
    tasks = load_mips_programs("mips_programs")
    total_tasks = len(tasks)

    # Initialize the scheduler
    scheduler = StaticTaskScheduler(cores)

    # Run the scheduler for Round-Robin policy
    scheduler.schedule_tasks(tasks, policy="round_robin")
    print_policy_results("Round-Robin", scheduler, cores, total_tasks)

    reset_cores(cores) # Reset the cores for the next policy

    # Run the scheduler for Shortest Job First (SJF) policy
    scheduler.schedule_tasks(tasks, policy="shortest_job_first")
    print_policy_results("Shortest Job First", scheduler, cores, total_tasks)
  
    reset_cores(cores) # Reset the cores for the next policy

    # Run the scheduler for First-Come, First-Served (FCFS) policy
    scheduler.schedule_tasks(tasks, policy="first_come_first_served") 
    print_policy_results("First-Come, First-Served", scheduler, cores, total_tasks)


if __name__ == "__main__":
    main()