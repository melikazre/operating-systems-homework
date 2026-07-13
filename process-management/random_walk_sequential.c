#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#define ITERATION 500000
int hist[25];
void sample(int iteration) {
    int i;
    for (i = 0; i < iteration; ++i) {
        int counter=0,num=0;
        for(int i=0;i<12;i++){
            num=rand()%101;
            if(num<=49) counter--;
            else counter++;
        }
        hist[counter+12]++;
    }
}
int main(){
    clock_t start , end;
    double time_consumed;
    start=clock();
    sample (ITERATION);
    for(int i=0;i<25;i++)
    printf("\n%d:%d  ",i-12,hist[i]);
    end=clock();
   time_consumed =((double)(end-start))/CLOCKS_PER_SEC;
   printf("\n***************"); 
   printf("\ntime_consumed:%f",time_consumed);
}
