class MIPScoreSimulator:
    """A class to simulate a MIPS core with basic instruction execution and performance metrics."""
    def __init__(self, core_id, clock_period):
        self.core_id = core_id # Unique identifier for the core
        self.clock_period = clock_period # Clock period in seconds
        self.program_counter = 0 # Program counter to track instruction execution
        self.registers = [0] * 32  # Simulating 32 MIPS registers
        self.memory = {}  # Simulating memory as a dictionary (address -> value)
        self.instructions = [] # List to hold instructions
        self.clock_cycles = 0 # Number of clock cycles executed
        self.execution_time = 0 # Execution time in seconds
        self.total_time = 0  # Total time the core was alloted
        self.completed = False # Flag to indicate if the task is completed

        """ Register aliases mapping for easier reference """
        self.register_aliases = {
            "zero": 0, "at": 1,
            "v0": 2, "v1": 3,
            "a0": 4, "a1": 5, "a2": 6, "a3": 7,
            "t0": 8, "t1": 9, "t2": 10, "t3": 11, "t4": 12, "t5": 13, "t6": 14, "t7": 15,
            "s0": 16, "s1": 17, "s2": 18, "s3": 19, "s4": 20, "s5": 21, "s6": 22, "s7": 23,
            "t8": 24, "t9": 25,
            "k0": 26, "k1": 27,
            "gp": 28, "sp": 29, "fp": 30, "ra": 31
        }

    def load_instructions(self, instructions):
        """Load instructions into the core."""
        self.instructions = instructions

    def execute(self):
        """Execute the loaded instructions in a loop until completion."""
        import time
        start_time = time.time() # Start time
        while self.program_counter < len(self.instructions):
            # Fetch the next instruction
            instruction = self.instructions[self.program_counter] # Fetch instruction
            current_pc=self.program_counter # Store the current program counter
            
            # Decode and execute the instruction
            self.execute_instruction(instruction)
            if self.program_counter == current_pc:
                self.program_counter += 1 # Increment program counter if no branch instruction was taken
                

            time.sleep(self.clock_period)  # Simulate the clock period
            self.clock_cycles += 1  # Increment clock cycle count

        # Record the total execution time
        self.execution_time = time.time() - start_time
        self.total_time += self.execution_time  # Add execution time to total time
        self.completed = True  # Mark the task as completed

    def calculate_idle_time(self):
        """Calculate the idle time of the core."""
        return self.total_time - self.execution_time
        
    def calculate_cpu_utilization(self):
        """Calculate CPU utilization as a percentage."""
        if self.total_time > 0:
            return (self.execution_time / self.total_time) * 100
        return 0  # Avoid division by zero

    def parse_register(self, reg):
        """Convert register names to register numbers."""
        reg = reg.strip(",")  # Remove trailing comma if present
        if reg.startswith("R"):  # Standard registers (e.g., R0, R1)
            return int(reg[1:])
        elif reg in self.register_aliases:  # Aliased registers (e.g., t0, a1)
            return self.register_aliases[reg]
        else:
            raise ValueError(f"Invalid register: {reg}")

    def execute_instruction(self, instruction):
        """Decode and execute a single instruction."""
        parts = instruction.split()
        op = parts[0].lower()

        if op == "load": # Load value from memory to register
            dest = self.parse_register(parts[1])  # Extract register number
            addr = self.parse_register(parts[2])  # Memory address
            self.registers[dest] = self.memory.get(addr, 0) # Load value from memory or default to 0
        
        elif op == "loadi": # Load immediate value into register
            dest = self.parse_register(parts[1])  
            addr = int(parts[2])  
            self.registers[dest] = addr

        elif op == "store": # Store value from register to memory
            src = self.parse_register(parts[1])
            addr = int(parts[2])
            self.memory[addr] = self.registers[src]

        elif op == "add": # Add two registers and store result in destination register
            dest = self.parse_register(parts[1])
            src1 = self.parse_register(parts[2])
            src2 = self.parse_register(parts[3])
            self.registers[dest] = self.registers[src1] + self.registers[src2]

        elif op == "addi": # Add immediate value to a register and store result in destination register
            dest = self.parse_register(parts[1])
            src = self.parse_register(parts[2])
            imm = int(parts[3])
            self.registers[dest] = self.registers[src] + imm

        elif op == "sub": # Subtract two registers and store result in destination register
            dest = self.parse_register(parts[1])
            src1 = self.parse_register(parts[2])
            src2 = self.parse_register(parts[3])
            self.registers[dest] = self.registers[src1] - self.registers[src2]

        elif op == "mul": # Multiply two registers and store result in destination register
            dest = self.parse_register(parts[1])
            src1 = self.parse_register(parts[2])
            src2 = self.parse_register(parts[3])
            self.registers[dest] = self.registers[src1] * self.registers[src2]

        elif op == "and": # Bitwise AND two registers and store result in destination register
            dest = self.parse_register(parts[1])
            src1 = self.parse_register(parts[2])
            src2 = self.parse_register(parts[3])
            self.registers[dest] = self.registers[src1] & self.registers[src2]

        elif op == "or": # Bitwise OR two registers and store result in destination register
            dest = self.parse_register(parts[1])
            src1 = self.parse_register(parts[2])
            src2 = self.parse_register(parts[3])
            self.registers[dest] = self.registers[src1] | self.registers[src2]

        elif op == "andi": # Bitwise AND immediate value with a register and store result in destination register
            dest = self.parse_register(parts[1])
            src = self.parse_register(parts[2])
            imm = int(parts[3])
            self.registers[dest] = self.registers[src] & imm

        elif op == "ori": # Bitwise OR immediate value with a register and store result in destination register
            dest = self.parse_register(parts[1])
            src = self.parse_register(parts[2])
            imm = int(parts[3])
            self.registers[dest] = self.registers[src] | imm

        elif op == "sll": # Shift left logical
            dest = self.parse_register(parts[1])
            src = self.parse_register(parts[2])
            shamt = int(parts[3])
            self.registers[dest] = self.registers[src] << shamt

        elif op == "srl": # Shift right logical
            dest = self.parse_register(parts[1])
            src = self.parse_register(parts[2])
            shamt = int(parts[3])
            self.registers[dest] = self.registers[src] >> shamt

        elif op == "slt": # Set less than
            dest = self.parse_register(parts[1])
            src1 = self.parse_register(parts[2])
            src2 = self.parse_register(parts[3])
            self.registers[dest] = int(self.registers[src1] < self.registers[src2])

        elif op == "beq": # Branch if equal
            src1 = self.parse_register(parts[1])
            src2 = self.parse_register(parts[2])
            offset = int(parts[3])
            if self.registers[src1] == self.registers[src2]:
                self.program_counter += offset
        
        elif op == "blt": # Branch if less than
            src1 = self.parse_register(parts[1])
            src2 = self.parse_register(parts[2])
            offset = int(parts[3])
            if self.registers[src1] < self.registers[src2]:
                self.program_counter += offset

        elif op == "bne": # Branch if not equal
            src1 = self.parse_register(parts[1])
            src2 = self.parse_register(parts[2])
            offset = int(parts[3])
            if self.registers[src1] != self.registers[src2]:
                self.program_counter += offset

        else:
            raise ValueError(f"Unsupported instruction: {instruction}")

    def get_metrics(self):
        return {
            "core_id": self.core_id, # Unique identifier for the core
            "clock_cycles": self.clock_cycles, # Number of clock cycles executed
            "execution_time": self.execution_time, # Execution time in seconds
            "idle_time": self.calculate_idle_time(), # Idle time in seconds
            "cpu_utilization": self.calculate_cpu_utilization(), # CPU utilization percentage
            "completed": self.completed, # Flag to indicate if the task is completed
            "registers": self.registers, # Current state of registers
            "memory": self.memory, # Current state of memory
        }