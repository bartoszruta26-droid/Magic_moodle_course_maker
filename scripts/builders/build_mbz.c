#include "mm_exec.h"
#include <string.h>
int main(int argc, char **argv) {
    const char *root = getenv("MAGIC_MOODLE_ROOT");
    if (!root || root[0] != '/') {
        fputs("Source scripts/config.sh to set an absolute MAGIC_MOODLE_ROOT.\n", stderr);
        return 2;
    }
    const char *suffix = "/scripts/moodle/course_backup.php";
    size_t length = strlen(root) + strlen(suffix) + 1;
    char *script = (char *)malloc(length);
    if (!script) { perror("malloc"); return 2; }
    snprintf(script, length, "%s%s", root, suffix);
    const char *const command[] = {"php", script};
    int status = mm_exec(argc, argv, command, sizeof(command) / sizeof(command[0]));
    free(script);
    return status;
}
