#include <stdio.h>
#include <stdlib.h>
#include <sys/shm.h>
#include <unistd.h>
#include <sys/ipc.h>
#include <sys/types.h>

#define SHARED_MEMORY_SIZE 1024

int main() {

    int shared_memory_id;
    key_t key;
    int* shared_data;
    key = ftok(".", 'S');
    shared_memory_id = shmget(key, SHARED_MEMORY_SIZE, 0644 | IPC_CREAT);
    shared_data = (int *)shmat(shared_memory_id, (void *)0, 0);
    pid_t child_pid = fork();

    if (child_pid == 0) {
        int i = 0;
        while (i < 3) {
            while(*shared_data == 0) {}
            printf("Child process : %d\n", *shared_data);
           
            *shared_data = 0;
            i++;
        }
    } else {
        int i = 1;
        while (i <= 3) {
            while(*shared_data != 0) {}
            *shared_data = rand() % 100 + 1; // Generate a random number between 1 and 100
            printf("Parent process : %d\n", *shared_data);
            i++;
        }
    }
    shmdt((void*)shared_data);
    shmctl(shared_memory_id, IPC_RMID, NULL);

    return 0;
}
