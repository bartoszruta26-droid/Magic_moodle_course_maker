#include "mm_exec.h"
int main(int argc, char **argv) {
    const char *const command[] = {"python3", "-m", "magic_moodle", "bank-to-xml"};
    return mm_exec(argc, argv, command, sizeof(command) / sizeof(command[0]));
}
