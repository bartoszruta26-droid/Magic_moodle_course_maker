CC ?= cc
CXX ?= c++
CFLAGS ?= -O2 -Wall -Wextra -Werror -std=c11
CXXFLAGS ?= -O2 -Wall -Wextra -Werror -std=c++17

.PHONY: builders test
builders: build/bin/build_course build/bin/build_quiz build/bin/build_mbz

build/bin:
	mkdir -p $@

build/bin/build_course: scripts/builders/build_course.c scripts/builders/mm_exec.h | build/bin
	$(CC) $(CFLAGS) $< -o $@

build/bin/build_quiz: scripts/builders/build_quiz.cpp scripts/builders/mm_exec.h | build/bin
	$(CXX) $(CXXFLAGS) $< -o $@

build/bin/build_mbz: scripts/builders/build_mbz.c scripts/builders/mm_exec.h | build/bin
	$(CC) $(CFLAGS) $< -o $@

test:
	python3 -m pytest -q
