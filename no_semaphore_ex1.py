#include <stdio.h>
#include <pthread.h>
#include <unistd.h>

int buffer = 0; // count of particles

void* producer(void* arg) {
    while (1) {
        printf("Producer: Producing P1\n");
        buffer++;  // insert only 1 (wrong)

        sleep(1);

        printf("Producer: Producing P2\n");
        buffer++;

        printf("Buffer count = %d\n", buffer);

        sleep(1);
    }
}

void* consumer(void* arg) {
    while (1) {
        if (buffer > 0) {
            printf("Consumer: Fetching P1\n");
            buffer--;

            sleep(1);

            if (buffer > 0) {
                printf("Consumer: Fetching P2\n");
                buffer--;
            } else {
                printf("❌ ERROR: Missing second particle!\n");
            }
        } else {
            printf("❌ ERROR: Buffer empty!\n");
        }

        sleep(2);
    }
}

int main() {
    pthread_t p, c;

    pthread_create(&p, NULL, producer, NULL);
    pthread_create(&c, NULL, consumer, NULL);

    pthread_join(p, NULL);
    pthread_join(c, NULL);

    return 0;
}