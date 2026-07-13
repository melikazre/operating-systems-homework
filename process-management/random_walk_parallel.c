#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/ipc.h>
#include <sys/shm.h>
#include <sys/sem.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <time.h>
#define ITERATION 500000

void SEM_OP(int sem_id, int sem_num, int sem_op, int sem_flg)
{
    struct sembuf op;
    op.sem_num = sem_num;
    op.sem_op = sem_op;
    op.sem_flg = sem_flg;
    semop(sem_id, &op, 1);
}

void sample(int sem_id, int *hist)
{
    int i;
    for (i = 0; i < ITERATION / 5; ++i)
    {
        SEM_OP(sem_id, 0, -1, 0);
        int counter = 0, num = 0;
        for (int i = 0; i < 12; i++)
        {
            num = rand() % 101;
            if (num <= 49)
                counter--;
            else
                counter++;
        }
        hist[counter + 12]++;
        SEM_OP(sem_id, 0, 1, 0);
    }
}

int main()
{
    clock_t start, end;
    double time_consumed;
    start = clock();
    int shm_id = shmget(IPC_PRIVATE, sizeof(int) * 25, IPC_CREAT | 0666);
    int *hist = (int *)shmat(shm_id, NULL, 0);
    for (int i = 0; i < 25; i++)
        hist[i] = 0;
    int sem_id = semget(IPC_PRIVATE, 1, IPC_CREAT | 0666);
    semctl(sem_id, 0, SETVAL, 1);
    int pid1, pid2, pid3, pid4, pid5;
    pid1 = fork();
    if (pid1 > 0)
        pid2 = fork();
    if (pid1 > 0 && pid2 > 0)
        pid3 = fork();
    if (pid1 > 0 && pid2 > 0 && pid3 > 0)
        pid4 = fork();
    if (pid1 > 0 && pid2 > 0 && pid3 > 0 && pid4 > 0)
        pid5 = fork();

    if (pid1 == 0 || pid2 == 0 || pid3 == 0 || pid4 == 0 || pid5 == 0)
    {

        sample(sem_id, hist);
        exit(0);
    }
    else
        for (int i = 0; i < 5; i++)
            wait(NULL);
    int c = 0;
    for (int i = 0; i < 25; i++)
    {
        c += hist[i];
    }
    printf("*****************");
    printf("\ntotal number of samples: %d\n", c);
    for (int i = 0; i < 25; i++)
        printf("\n%d:%d  ", i - 12, hist[i]);
    shmdt(hist);
    shmctl(shm_id, IPC_RMID, NULL);
    semctl(sem_id, 0, IPC_RMID, 0);
    end = clock();
    time_consumed = ((double)(end - start)) / CLOCKS_PER_SEC;
    printf("\n\ntime_consumed: %f", time_consumed);

    return 0;
}
