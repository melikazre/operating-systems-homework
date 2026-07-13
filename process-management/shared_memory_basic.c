#include <stdio.h>
#include <stdlib.h>
#include <sys/shm.h>
#include <unistd.h>
#include <sys/ipc.h>
#include <sys/types.h>
#define S_SIZE 1024

int main() {
	int shmid;
	key_t key;
	int* data;
	key = ftok(".", 'S');
	shmid = shmget(key, S_SIZE, 0644 | IPC_CREAT);
	data = (int *)shmat(shmid, (void *)0, 0);
	pid_t p = fork();

	if (p==0 ) {
		for(int i=0; i<5; i++) {
			while(*data==0) {}
			printf("Chid process recieved :%d\n", *data);
			*data=0;
		}
	}     else {
		for(int i=1; i<=5; i++) {
			while(*data!=0) {}
			*data=rand()%10+1;
			printf("Parent process writing :%d\n",*data);

		}
	}
	shmdt((void*)data);
	shmctl(shmid, IPC_RMID, NULL);


	return 0;
}
