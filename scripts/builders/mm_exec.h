/* POSIX compatibility launcher; never invokes a shell. */
#ifndef MM_EXEC_H
#define MM_EXEC_H
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
static inline int mm_exec(int argc, char **argv, const char *const *prefix, size_t count) {
    char **args = (char **)calloc(count + (size_t)argc, sizeof(*args));
    if (!args) { perror("calloc"); return 2; }
    for (size_t i = 0; i < count; ++i) args[i] = (char *)prefix[i];
    for (int i = 1; i < argc; ++i) args[count + (size_t)i - 1] = argv[i];
    execvp(args[0], args);
    perror("execvp");
    free(args);
    return 127;
}
#endif
