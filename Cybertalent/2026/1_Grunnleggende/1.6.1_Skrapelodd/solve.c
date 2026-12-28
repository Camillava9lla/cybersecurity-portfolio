#include <stdio.h>
#include <stdlib.h>

int main(int c, char **v) {
    unsigned long long t = strtoull(v[1], 0, 10);
    unsigned long long M = (1ULL << 48) - 1;

    for (unsigned long long s = 0; s < 1000000; s++) {
        unsigned long long r =
            ((t * 1000000 + s) ^ 0x5DEECE66DULL) & M;

        int n = 0;

        for (int i = 0; i < 16; i++) {
            r = (r * 0x5DEECE66DULL + 0xB) & M;
            n += (r >> 44) == 15;
        }

        if (n >= 8)
            printf("%llu: %d nisser\n", s, n);
    }
}
