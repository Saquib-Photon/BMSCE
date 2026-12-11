
#include <stdio.h>

int min(int x, int y) {
    return (x < y) ? x : y;
}

int main() {
    int drop = 0, mini, nsec, cap;
    int count = 0, i, inp[25], process;

    printf("Enter the bucket size:\n");
    scanf("%d", &cap);

    printf("Enter the processing rate:\n");
    scanf("%d", &process);

    printf("Enter the number of seconds you want to simulate:\n");
    scanf("%d", &nsec);

    for (i = 0; i < nsec; i++) {
        printf("Enter the size of packet entering at %d sec:\n", i + 1);
        scanf("%d", &inp[i]);
    }

    printf("\nSecond | Received | Sent | Left | Dropped\n");
    printf("------------------------------------------\n");

    for (i = 0; i < nsec; i++) {
        count += inp[i];

        if (count > cap) {
            drop = count - cap;
            count = cap;
        }

        mini = min(count, process);

        printf("%d\t %d\t %d\t %d\t %d\n",
               i + 1, inp[i], mini, count - mini, drop);

        count -= mini;
        drop = 0;
    }

    while (count != 0) {
        i++;
        mini = min(count, process);

        printf("%d\t 0\t %d\t %d\t 0\n",
               i, mini, count - mini);

        count -= mini;
    }

    return 0;
}
