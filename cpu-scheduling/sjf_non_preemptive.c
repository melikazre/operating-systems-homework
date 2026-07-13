#include <stdio.h>
#include <stdlib.h>

struct Process {
    int id;
    int burstTime;
    int waitingTime;
    int turnaroundTime;
};


int compareBurstTime(const void* a, const void* b) {
    return ((const struct Process*)a)->burstTime - ((const struct Process*)b)->burstTime;
}


void sjfNonPreemptive(struct Process* processes, int numProcesses) {
    float totalWaitingTime = 0;
    float totalTurnaroundTime = 0;


    qsort(processes, numProcesses, sizeof(struct Process), compareBurstTime);

    int currentTime = 0;
    for (int i = 0; i < numProcesses; ++i) {

        processes[i].turnaroundTime = currentTime + processes[i].burstTime;


        processes[i].waitingTime = currentTime;


        currentTime += processes[i].burstTime;


        totalWaitingTime += processes[i].waitingTime;
        totalTurnaroundTime += processes[i].turnaroundTime;
    }


    printf("Process\tWaiting Time\tTurnaround Time\n");
    for (int i = 0; i < numProcesses; ++i) {
        printf("%d\t%d\t\t%d\n", processes[i].id, processes[i].waitingTime, processes[i].turnaroundTime);
    }


    printf("Average waiting time: %.2f\n", totalWaitingTime / numProcesses);
    printf("Average turnaround time: %.2f\n", totalTurnaroundTime / numProcesses);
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
        printf("Burst Time: ");
        scanf("%d", &processes[i].burstTime);
    }

    sjfNonPreemptive(processes, numProcesses);


    free(processes);

    return 0;
}
