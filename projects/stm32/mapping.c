#include <assert.h>
#include <stdint.h>
#include <stdio.h>

static unsigned duty(uint8_t low, uint8_t high) {
    unsigned y = low | ((high & 3u) << 8);
    if (y <= 213u) return 0;
    if (y >= 833u) return 100;
    return (y - 213u) * 100u / 620u;
}

int main(void) {
    assert(duty(11, 2) == 50);
    unsigned previous = 0;
    for (unsigned y = 0; y < 1024; ++y) {
        uint8_t lo = (uint8_t)y, hi = (uint8_t)(y >> 8);
        unsigned value = duty(lo, hi);
        assert(value == duty(lo, hi | 0xfcu));
        assert(value >= previous && value <= 100);
        if (y <= 213) assert(value == 0);
        if (y >= 833) assert(value == 100);
        previous = value;
    }
    puts("1024 readings passed");
}
