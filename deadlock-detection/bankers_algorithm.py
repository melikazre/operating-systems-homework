# Python3 program to illustrate Banker's Algorithm

# Function to find the need of each process
def calculateNeed(need, maxm, allot, P, R):
    # Calculating Need of each process
    for i in range(P):
        for j in range(R):
            # Need of instance = max instance - allocated instance
            need[i][j] = maxm[i][j] - allot[i][j]

# Function to find if the system is in a safe state or not
def isSafe(processes, avail, maxm, allot, P, R):
    need = [[0] * R for _ in range(P)]
    
    # Function to calculate need matrix
    calculateNeed(need, maxm, allot, P, R)

    # Mark all processes as unfinished
    finish = [False] * P
    
    # To store safe sequence
    safeSeq = [0] * P 

    # Make a copy of available resources
    work = avail[:]

    # While all processes are not finished or system is not in safe state
    count = 0
    while count < P:
        # Find a process which is not finished and whose needs can be satisfied with current work[] resources
        found = False
        for p in range(P): 
            # First check if a process is finished, if no, go for next condition
            if not finish[p]:
                # Check if for all resources of current process need is less than work
                if all(need[p][j] <= work[j] for j in range(R)):
                    # Add the allocated resources of current process to the available/work resources i.e., free the resources
                    for k in range(R):
                        work[k] += allot[p][k]
                    # Add this process to safe sequence
                    safeSeq[count] = p
                    count += 1
                    # Mark this process as finished
                    finish[p] = True
                    found = True
        
        # If we could not find a next process in safe sequence
        if not found:
            print("System is not in safe state")
            return False
        
    # If system is in safe state then safe sequence will be as below
    print("System is in safe state.\nSafe sequence is:", safeSeq)
    return True

# Function to get user inputs for the Banker's Algorithm
def get_user_inputs():
    P = int(input("Enter the number of processes: "))
    R = int(input("Enter the number of resources: "))

    processes = list(range(P))

    avail = [int(x) for x in input(f"Enter the available instances of {R} resources (space-separated): ").split()]

    maxm = []
    for i in range(P):
        maxm.append([int(x) for x in input(f"Enter the maximum demand of resources for process {i} (space-separated): ").split()])

    allot = []
    for i in range(P):
        allot.append([int(x) for x in input(f"Enter the allocated resources for process {i} (space-separated): ").split()])

    return processes, avail, maxm, allot, P, R

# Driver code
if __name__ == "__main__":
    processes, avail, maxm, allot, P, R = get_user_inputs()
    isSafe(processes, avail, maxm, allot, P, R)
