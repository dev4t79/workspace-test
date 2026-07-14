# 1. Variables and Data Types
target_system = "Mainframe"      # String
iteration_count = 3              # Integer
is_active = True                 # Boolean

# 2. Lists (Arrays)
protocols = ["Alpha", "Beta", "Gamma", "Delta"]

# 3. Conditional Logic and Loops
if is_active:
    print(f"Target '{target_system}' is active. Initiating sequence...")
    
    # 'range(3)' generates numbers 0, 1, 2
    for i in range(iteration_count):
        current_protocol = protocols[i]
        
        # f-strings allow direct variable injection inside curly braces
        print(f"  [+] Executing iteration {i}: Protocol {current_protocol}")
        
        # Nested conditional logic
        if current_protocol == "Beta":
            print("      -> WARNING: Beta protocol requires elevated checks.")
            
else:
    print("System is inactive. Halting execution.")
