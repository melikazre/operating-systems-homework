#include <stdio.h>
#include <stdlib.h>

struct Process {
    int id;
    int serviceTime;
    int priority;
    int waitingTime;
};


int comparePriority(const void* a, const void* b) {
    return ((const struct Process*)a)->priority - ((const struct Process*)b)->priority;
}


void priorityScheduling(struct Process* processes, int numProcesses) {
    float totalWaitingTime = 0;
    float totalTurnaroundTime = 0;


    qsort(processes, numProcesses, sizeof(struct Process), comparePriority);

    int currentTime = 0;
    for (int i = 0; i < numProcesses; ++i) {
       
        processes[i].waitingTime = currentTime;

       
        int TurnaroundTime = processes[i].waitingTime + processes[i].serviceTime;

        
        totalTurnaroundTime += TurnaroundTime;

        
        currentTime += processes[i].serviceTime;

       
        totalWaitingTime += processes[i].waitingTime;
    }

   
    printf("Process\tWaiting Time\tTurnaround Time\n");
    for (int i = 0; i < numProcesses; ++i) {
        printf("%d\t%d\t\t%d\n", processes[i].id, processes[i].waitingTime, processes[i].waitingTime + processes[i].serviceTime);
    }

    
    printf("Average waiting time: %.2f\n", totalWaitingTime / numProcesses);
    printf("Average Turnaround time: %.2f\n", totalTurnaroundTime / numProcesses);
}

int main() {
    int numProcesses;
    printf("Enter the number of processes: ");
    scanf("%d", &numProcesses);

    struct Process* processes = (struct Process*)malloc(numProcesses * sizeof(struct Process));

    for (int i = 0; i < numProcesses; ++i) {
        printf("Enter details for Process %d:\n", i + 1);
        printf("ID: ");
        scanf("%d", &processes[i].id);
        printf("Service Time: ");
        scanf("%d", &processes[i].serviceTime);
        printf("Priority: ");
        scanf("%d", &processes[i].priority);
    }

    
    processes[0].waitingTime = 0;

    priorityScheduling(processes, numProcesses);

   
    free(processes);

    return 0;
}
