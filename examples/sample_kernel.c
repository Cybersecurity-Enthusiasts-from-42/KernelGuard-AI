#include <linux/kernel.h>
#include <linux/slab.h>
#include <linux/spinlock.h>

static spinlock_t my_lock;

int dangerous_function(char *src) {
    char *buf = kmalloc(128, GFP_KERNEL); // unchecked alloc
    strcpy(buf, src); // unsafe copy
    spin_lock(&my_lock);
    // oops: no unlock here
    return 0;
}

int huge_function(void) {
    int i = 0;
    // artificially long function body
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    i += 1;
    return i;
}
