
#include <stdio.h>

int min(int a, int b) {
    return (a < b) ? a : b;
}

int main() {
    int cap, process, n, interval;
    int inp[100], count = 0;
    int drop, sent, left;
    int i, sec = 0;

    printf("Enter bucket size: ");
    scanf("%d", &cap);

    printf("Enter output rate (Mbps): ");
    scanf("%d", &process);

    printf("Enter number of packets: ");
    scanf("%d", &n);

    printf("Enter interval between packets (seconds): ");
    scanf("%d", &interval);

    for (i = 0; i < n; i++) {
        printf("Enter packet size %d: ", i + 1);
        scanf("%d", &inp[i]);
    }

    printf("\nSecond | Received | Sent | Left | Dropped\n");

    for (i = 0; i < n; i++) {
        sec += interval;
        drop = 0;

        count += inp[i];

        if (count > cap) {
            drop = count - cap;
            count = cap;
        }

        sent = min(count, process * interval);
        count -= sent;

        printf("%6d | %8d | %4d | %4d | %7d\n",
               sec, inp[i], sent, count, drop);

        // Empty the bucket before the next packet arrives
        while (i < n - 1 && count > 0) {
            sec += interval;
            sent = min(count, process * interval);
            count -= sent;

            printf("%6d | %8d | %4d | %4d | %7d\n",
                   sec, 0, sent, count, 0);
        }
    }

    // Drain the remaining bucket after the last packet
    while (count > 0) {
        sec += interval;
        sent = min(count, process * interval);
        count -= sent;

        printf("%6d | %8d | %4d | %4d | %7d\n",
               sec, 0, sent, count, 0);
    }

    return 0;
}
