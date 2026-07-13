#include <stdio.h>

#define MAX_PROCESS 10

struct Process {
    int id;
    int serviceTime;
    int remainingTime;
    int waitingTime;
    int turnaroundTime; 
};


void roundRobinScheduling(struct Process processes[], int numProcesses, int quantum) {
    int currentTime = 0;

  
    for (int i = 0; i < numProcesses; ++i) {
        processes[i].remainingTime = processes[i].serviceTime;
        processes[i].waitingTime = 0;
        processes[i].turnaroundTime = 0;
    }


    while (1) {
        int allProcessesCompleted = 1; 


        for (int i = 0; i < numProcesses; ++i) {
            
            if (processes[i].remainingTime > 0) {
                allProcessesCompleted = 0; //false

                
                int executeTime = (processes[i].remainingTime > quantum) ? quantum : processes[i].remainingTime;
                currentTime += executeTime;
                processes[i].remainingTime -= executeTime;


                for (int j = 0; j < numProcesses; ++j) {
                    if (j != i && processes[j].remainingTime > 0) {
                        processes[j].waitingTime += executeTime;
                    }
                }
 
                
                printf("Time %d: Process %d\n", currentTime, processes[i].id);

               
                if (processes[i].remainingTime == 0) {
                   
                    processes[i].turnaroundTime = currentTime;

                   
                    printf("Time %d: Process %d completed\n", currentTime, processes[i].id);
                }
            }
        }

        
        if (allProcessesCompleted)
            break;
    }

    
    float totalWaitingTime = 0;
    float totalTurnaroundTime = 0;
    for (int i = 0; i < numProcesses; ++i) {
        totalWaitingTime += processes[i].waitingTime;
        totalTurnaroundTime += processes[i].turnaroundTime;
    }
    float avgWaitingTime = totalWaitingTime / numProcesses;
    float avgTurnaroundTime = totalTurnaroundTime / numProcesses;
    printf("Average waiting time for each process: %.2f\n", avgWaitingTime);
    printf("Average turnaround time for each process: %.2f\n", avgTurnaroundTime);
}

int main() {
    int numProcesses, quantum;
    printf("Enter the number of processes: ");
    scanf("%d", &numProcesses);

    struct Process processes[MAX_PROCESS];
    for (int i = 0; i < numProcesses; ++i) {
        printf("Enter details for Process %d:\n", i + 1);
        processes[i].id = i + 1;
        printf("Service Time: ");
        scanf("%d", &processes[i].serviceTime);
    }

    printf("Enter the time quantum: ");
    scanf("%d", &quantum);

    roundRobinScheduling(processes, numProcesses, quantum);

    return 0;
}
