#include <stdio.h>
#include <stdlib.h>

struct Process {
    int pid;
    int burstTime;
    int waitingTime;
    int TurnaroundTime; 
};


void FCFS(struct Process* processes, int numProcesses) {
    float totalWaitingTime = 0;
    float totalTurnaroundTime = 0;

    printf("Process\tWaiting Time\tTurnaround Time\n");

    
    for (int i = 0; i < numProcesses; ++i) {
    
        processes[i].waitingTime = (i == 0) ? 0 : processes[i - 1].waitingTime + processes[i - 1].burstTime;
        totalWaitingTime += processes[i].waitingTime;

        
        processes[i].TurnaroundTime = processes[i].waitingTime + processes[i].burstTime;
        totalTurnaroundTime += processes[i].TurnaroundTime;

        
        printf("%d\t%d\t\t%d\n", processes[i].pid, processes[i].waitingTime, processes[i].TurnaroundTime);
    }

    
    printf("Average Waiting Time: %.2f\n", totalWaitingTime / numProcesses);
    printf("Average Turnaround Time: %.2f\n", totalTurnaroundTime / numProcesses);
}

int main() {
    int numProcesses;
    printf("Enter the number of processes: ");
    scanf("%d", &numProcesses);

    struct Process* processes = (struct Process*)malloc(numProcesses * sizeof(struct Process));

    
    for (int i = 0; i < numProcesses; ++i) {
        printf("Enter details for Process %d:\n", i + 1);
        printf("PID: ");
        scanf("%d", &processes[i].pid);
        printf("Burst Time: ");
        scanf("%d", &processes[i].burstTime);
    }

    FCFS(processes, numProcesses);

    
    free(processes);

    return 0;
}
